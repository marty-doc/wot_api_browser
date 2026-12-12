# -*- coding: utf-8 -*-
"""Standalone conservative .primitives_processed reader/writer. Python 2.7 / 3.x."""
from __future__ import print_function
import os,sys,json,struct,base64,hashlib,traceback,tempfile

MAGIC=b"\x65\x4e\xa1\x42"
MAX_SECTIONS=100000
MAX_ITEMS=10000000
LAYOUTS={
 "set3/xyznuvtbpc":(32,False,True),
 "set3/xyznuvpc":(24,False,False),
 "set3/xyznuviiiwwtbpc":(40,True,True),
 "xyznuvtb":(32,False,True),
 "xyznuviiiwwtb":(37,True,True),
 "xyznuv":(24,False,False)
}
def u32(d,o):
 if o<0 or o+4>len(d): raise ValueError("u32 read outside file at %d"%o)
 return struct.unpack_from("<I",d,o)[0]
def b64(d): return base64.b64encode(d).decode("ascii")
def unb64(s): return base64.b64decode(s or "")
def hx(d): return "".join("%02x"%(x if isinstance(x,int) else ord(x)) for x in d)
def unhex(s):
 if len(s)%2: raise ValueError("Invalid hex field")
 return bytes(bytearray(int(s[i:i+2],16) for i in range(0,len(s),2)))
def fixed(d,o,n):
 if o<0 or o+n>len(d): raise ValueError("Fixed string outside section")
 raw=d[o:o+n]; val=raw.split(b"\x00",1)[0]
 try: name=val.decode("ascii")
 except Exception: name=val.decode("latin1")
 return name,raw
def byte_values(d): return [x if isinstance(x,int) else ord(x) for x in d]
def parse_directory(data):
 if len(data)<8 or data[:4]!=MAGIC: raise ValueError("Invalid primitives_processed magic")
 table_len=u32(data,len(data)-4); table_start=len(data)-4-table_len
 if table_start<4: raise ValueError("Section table starts before data area")
 cur,off=table_start,4; sections=[]
 while cur<len(data)-4:
  if len(sections)>=MAX_SECTIONS or cur+24>len(data)-4: raise ValueError("Invalid section table record")
  length=u32(data,cur); reserved=data[cur+4:cur+20]; name_len=u32(data,cur+20); cur+=24
  if name_len>len(data) or cur+name_len>len(data)-4: raise ValueError("Invalid section name length")
  nr=data[cur:cur+name_len]; cur+=name_len; npad=(-name_len)%4
  if cur+npad>len(data)-4: raise ValueError("Truncated section name padding")
  namepad=data[cur:cur+npad]; cur+=npad
  try: name=nr.decode("utf-8")
  except Exception: name=nr.decode("latin1")
  if off+length>table_start: raise ValueError("Section exceeds data area: "+name)
  dpad=(-length)%4; dp=data[off+length:off+length+dpad]
  sections.append({"name":name,"offset":off,"length":length,"reserved_hex":hx(reserved),
   "name_raw_base64":b64(nr),"name_padding_hex":hx(namepad),"data_padding_hex":hx(dp)})
  off+=length+dpad
 if cur!=len(data)-4 or off!=table_start: raise ValueError("Section directory/data size mismatch")
 return sections,table_start,table_len
def decode_vertices(raw):
 if len(raw)<68: raise ValueError("Vertex section header truncated")
 name,_=fixed(raw,0,64); count=u32(raw,64); head=68; prefix=None
 if name.startswith("BPVT"):
  if len(raw)<136: raise ValueError("BPVT extended header truncated")
  prefix=name; name,_=fixed(raw,68,64); count=u32(raw,132); head=136
 layout=LAYOUTS.get(name)
 base={"kind":"vertices","detected_type":name,"count":count,"header_length":head,
       "raw_header_base64":b64(raw[:head])}
 if not layout:
  base.update({"type":"unknown","status":"UNKNOWN","stride":None})
  return base
 stride,skinned,tb=layout
 if count>MAX_ITEMS or head+count*stride!=len(raw):
  raise ValueError("Vertex payload length mismatch")
 base.update({"type":name,"status":"decoded","stride":stride})
 records=[]
 for i in range(count):
  rec=raw[head+i*stride:head+(i+1)*stride]
  x,y,z=struct.unpack_from("<3f",rec,0); normal=u32(rec,12); uv=struct.unpack_from("<2f",rec,16)
  item={"index":i,"position":[x,y,z],"normal_packed_u32":normal,"uv":list(uv),"raw_base64":b64(rec)}
  p=24
  if skinned:
   item["bone_indices"]=byte_values(rec[p:p+3]); p+=3
   if stride==40: item["bone_indices_extra"]=byte_values(rec[p:p+3]); p+=3
   item["weights_u8"]=byte_values(rec[p:p+2]); p+=2
  if tb: item["tangent_packed_u32"]=u32(rec,p); item["binormal_packed_u32"]=u32(rec,p+4)
  records.append(item)
 base["records"]=records
 return base
def decode_indices(raw):
 if len(raw)<72: raise ValueError("Index section header truncated")
 name,_=fixed(raw,0,64)
 if name not in ("list","list32"):
  return {"kind":"indices","type":"unknown","status":"UNKNOWN","detected_type":name}
 count=u32(raw,64); groups_count=u32(raw,68); width=4 if name=="list32" else 2
 if count%3 or count>MAX_ITEMS or groups_count>MAX_ITEMS: raise ValueError("Invalid index/group count")
 end=72+count*width
 if end+groups_count*16!=len(raw): raise ValueError("Index payload length mismatch")
 triangles=[]
 for i in range(count//3):
  tri=struct.unpack_from("<3I" if width==4 else "<3H",raw,72+i*3*width)
  triangles.append(list(tri))
 groups=[]
 for i in range(groups_count):
  po,pc,vo,vc=struct.unpack_from("<4I",raw,end+i*16)
  if po%3 or po//3+pc>count//3: raise ValueError("Primitive group index range invalid")
  groups.append({"index":i,"primitives_offset":po,"primitives_offset_unit":"scalar_indices",
                 "primitives_count":pc,"vertices_offset":vo,"vertices_count":vc})
 return {"kind":"indices","type":name,"status":"decoded","index_width":width,
         "index_value_count":count,"triangle_count":count//3,"group_count":groups_count,
         "triangles":triangles,"groups":groups,"raw_header_base64":b64(raw[:72])}
def decode_document(path):
 with open(path,"rb") as f: data=f.read()
 sections,table_start,table_len=parse_directory(data); decoded=[]
 for meta in sections:
  raw=data[meta["offset"]:meta["offset"]+meta["length"]]; low=meta["name"].lower()
  try:
   if low in ("indices","index") or low.endswith((".indices",".index")): item=decode_indices(raw)
   elif low in ("vertices","vertex") or low.endswith((".vertices",".vertex")): item=decode_vertices(raw)
   elif len(raw)>=136 and raw[:4]==b"BPVS":
    prefix,_=fixed(raw,0,64); typ,_=fixed(raw,68,64)
    item={"kind":"vertex_stream_unknown","type":"unknown","status":"UNKNOWN",
          "prefix":prefix,"detected_type":typ,"count":u32(raw,132),"raw_header_base64":b64(raw[:136])}
   else: item={"kind":"unknown","type":"unknown","status":"UNKNOWN"}
  except Exception as exc: item={"kind":"unknown","type":"unknown","status":"UNKNOWN","parse_error":str(exc)}
  item.update(meta); item["raw_base64"]=b64(raw); item["sha256"]=hashlib.sha256(raw).hexdigest()
  decoded.append(item)
 return {"format":"BigWorld/WoT primitives_processed","schema_version":1,
  "resource_extension":".primitives_processed","source_file":os.path.basename(path),
  "source_size":len(data),"source_sha256":hashlib.sha256(data).hexdigest(),
  "section_table":{"offset":table_start,"length":table_len,"trailer_u32":table_len},
  "section_count":len(decoded),"sections":decoded,
  "preservation":"Raw bytes are retained for every section; unknown sections are not interpreted."}
def encode_document(doc):
 if doc.get("format")!="BigWorld/WoT primitives_processed": raise ValueError("Not primitives_processed JSON")
 out=[MAGIC]; records=[]
 for sec in doc.get("sections",[]):
  raw=unb64(sec.get("raw_base64",""))
  if len(raw)!=int(sec.get("length",-1)): raise ValueError("Raw section length mismatch")
  name=unb64(sec.get("name_raw_base64","")) or sec.get("name","").encode("utf-8")
  reserved=unhex(sec.get("reserved_hex",""))
  dp=unhex(sec.get("data_padding_hex","")); np=unhex(sec.get("name_padding_hex",""))
  if len(reserved)!=16 or len(dp)!=((-len(raw))%4) or len(np)!=((-len(name))%4):
   raise ValueError("Invalid preserved directory metadata")
  out.extend([raw,dp])
  records.append(struct.pack("<I",len(raw))+reserved+struct.pack("<I",len(name))+name+np)
 directory=b"".join(records); out.extend([directory,struct.pack("<I",len(directory))])
 return b"".join(out)
def stats(doc):
 r={"section_count":len(doc.get("sections",[])),"vertices":0,"triangles":0,"groups":0,"unknown_sections":0}
 for s in doc.get("sections",[]):
  if s.get("status")=="UNKNOWN": r["unknown_sections"]+=1
  if s.get("kind")=="vertices" and s.get("status")=="decoded": r["vertices"]+=int(s.get("count",0))
  if s.get("kind")=="indices" and s.get("status")=="decoded":
   r["triangles"]+=int(s.get("triangle_count",0)); r["groups"]+=int(s.get("group_count",0))
 return r
def run_worker(req):
 op=req.get("operation",""); src=req.get("input_path"); dst=req.get("output_path")
 r={"status":"error","operation":op,"input_path":src,"output_path":dst,
    "code":"WORKER_ERROR","message":"","warnings":[],"details":{}}
 try:
  if op not in ("decode","analyze","check","encode","roundtrip"): raise ValueError("Unsupported operation")
  if not src or not os.path.isfile(src): raise ValueError("Input file does not exist")
  if op=="encode":
   with open(src,"r") as f: doc=json.load(f)
   if doc.get("resource_extension") not in (None,".primitives_processed"):
    raise ValueError("Typed JSON belongs to another resource type")
   raw=encode_document(doc)
   if not dst: dst=os.path.splitext(src)[0]+".encoded.primitives_processed"
   if os.path.abspath(dst)==os.path.abspath(src): raise ValueError("Output path must not overwrite input file")
   _atomic_write(dst,raw)
   r.update({"status":"success","code":"OK","message":"Original section payloads rebuilt; geometry edits are not serialized yet",
    "warnings":["Vertex/index JSON edits are not yet written to binary payloads."],"details":{"output_size":len(raw)}})
  else:
   if src.lower().endswith(".json"):
    with open(src,"r") as f: doc=json.load(f)
   else: doc=decode_document(src)
   details=stats(doc)
   if op=="decode":
    if not dst: dst=src+".json"
    if os.path.abspath(dst)==os.path.abspath(src): raise ValueError("Output path must not overwrite input file")
    with open(dst,"w") as f: json.dump(doc,f,ensure_ascii=True,indent=2,sort_keys=True)
   elif op=="roundtrip":
    raw=encode_document(doc)
    if not dst: dst=src+".roundtrip"
    if os.path.abspath(dst)==os.path.abspath(src): raise ValueError("Output path must not overwrite input file")
    _atomic_write(dst,raw)
    same=None
    if not src.lower().endswith(".json"):
     with open(src,"rb") as f: same=f.read()==raw
    details["byte_identical_to_source"]=same; details["output_size"]=len(raw)
   r.update({"status":"success","code":"OK","message":"primitives_processed "+op+" completed","details":details})
  r["output_path"]=dst
 except Exception as exc:
  r.update({"status":"error","code":"WORKER_ERROR","message":str(exc),"details":{"traceback":traceback.format_exc()}})
 return r
def _atomic_write(path,data):
 folder=os.path.dirname(os.path.abspath(path))
 if not os.path.isdir(folder): os.makedirs(folder)
 fd,tmp=tempfile.mkstemp(prefix=".bw_prim_",dir=folder)
 try:
  f=os.fdopen(fd,"wb"); f.write(data); f.flush(); f.close()
  if os.path.exists(path): os.remove(path)
  os.rename(tmp,path)
 except Exception:
  try: os.remove(tmp)
  except Exception: pass
  raise
def main(argv=None):
 argv=list(sys.argv[1:] if argv is None else argv)
 if argv==["--stdio"]:
  try: req=json.loads(sys.stdin.read() or "{}")
  except Exception: req={"operation":"invalid"}
  r=run_worker(req); sys.stdout.write(json.dumps(r,ensure_ascii=True)+"\n")
  return 0 if r["status"]=="success" else 2
 if len(argv)<2:
  print("Usage: primitives_processed_worker.py decode|analyze|check|encode|roundtrip INPUT [OUTPUT]"); return 1
 r=run_worker({"operation":argv[0],"input_path":argv[1],"output_path":argv[2] if len(argv)>2 else None})
 print(json.dumps(r,ensure_ascii=True,indent=2)); return 0 if r["status"]=="success" else 2
if __name__=="__main__": sys.exit(main())
