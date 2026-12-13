# -*- coding: utf-8 -*-
from __future__ import print_function
"""Hierarchical evidence-oriented WoT client knowledge taxonomy (Python 2.7)."""
import datetime
import hashlib
import json
import os
import re
import threading

MAX_FILE_BYTES = 99 * 1024 * 1024
SHARD_BYTES = 80 * 1024 * 1024

# Each domain is a permanent top-level branch. Topics are folders below it.
DOMAINS = [
 ('00_runtime_environment','Runtime environment and process',[
  ('01_python_runtime','Python runtime, interpreter and OS'),
  ('02_client_build','Client build and platform'),
  ('03_loaded_modules','Loaded modules and import namespace'),
  ('04_paths_configuration','Search paths and configuration')]),
 ('01_cpp_core','Native engine and C/C++ extensions',[
  ('01_bigworld','BigWorld engine bridge'),('02_resmgr_vfs','ResMgr and virtual filesystem'),
  ('03_math_types','Math, vectors, matrices and native value types'),
  ('04_gui_render','GUI, Scaleform, Gameface and rendering'),
  ('05_physics_world','Physics, collision, spaces and world services'),
  ('06_audio_input','Audio, Wwise, input and devices'),
  ('07_native_extensions','Wargaming/Lesta native extensions'),
  ('08_hidden_native_types','Opaque native classes and undocumented bindings')]),
 ('02_python_scripts','Python 2.7 client architecture',[
  ('01_bootstrap_lifecycle','Bootstrap and application lifecycle'),
  ('02_packages_modules','Packages, modules and import relationships'),
  ('03_classes_methods','Classes, inheritance, methods and descriptors'),
  ('04_gui','GUI screens, controllers and UI application layers'),
  ('05_gameplay','Gameplay, vehicles, avatar and battle logic'),
  ('06_items_economy','Items, vehicles, equipment, crew and economy'),
  ('07_account_services','Account, inventory, hangar and session services'),
  ('08_messaging_events','Events, callbacks, notifications and messaging'),
  ('09_dependency_injection','Dependency injection, skeletons and services'),
  ('10_shared_utilities','Helpers, common utilities and shared code'),
  ('11_other_packages','Other discovered Python packages')]),
 ('03_data_resources','Static data and resource formats',[
  ('01_vfs_namespace','VFS roots, directories and resource provenance'),
  ('02_packages_archives','PKG containers and archive members'),
  ('03_xml_datasect','XML, DataSection and compiled XML'),
  ('04_entity_data','Entity definitions and shared schemas'),
  ('05_vehicles_items','Vehicle, module, ammunition, crew and item data'),
  ('06_maps_spaces','Maps, spaces, terrain and world geometry'),
  ('07_models_geometry','Models, visual_processed and primitives_processed'),
  ('08_textures_materials','DDS textures, materials and shaders'),
  ('09_gui_assets','GUI layouts, SWF, Gameface, fonts and localisation'),
  ('10_audio_effects','Audio banks, particles, effects and animation'),
  ('11_other_formats','Other formats and unidentified binary payloads')]),
 ('04_network_contracts','Client/server contracts and replication',[
  ('01_entity_definitions','Entity .def schemas'),('02_interfaces','Reusable entity interfaces'),
  ('03_properties','Replicated properties and flags'),('04_rpc_methods','Client, cell and base RPC methods'),
  ('05_network_runtime','Runtime proxies, channels and message dispatch')]),
 ('05_live_runtime','Live objects and state-dependent runtime',[
  ('01_login','Login and account selection state'),('02_hangar','Hangar and selected vehicle state'),
  ('03_battle','Battle session and in-battle runtime state'),('04_replay_observer','Replay and observer states'),
  ('05_player_session','Player/session object types and safe metadata'),('06_entities','Live entity classes and relationships'),
  ('07_controllers_services','Live controllers and service instances'),('08_ui_runtime','Live UI roots and views')]),
 ('06_execution_flows','Execution paths and behavior relationships',[
  ('01_startup_flow','Startup and initialization sequences'),('02_state_transitions','Login, hangar and battle transitions'),
  ('03_call_graph','Static and observed call relationships'),('04_event_flows','Event subscriptions and callbacks'),
  ('05_resource_loading','Resource consumers, loaders and caches'),('06_ui_flows','Screen navigation and UI event flows'),
  ('07_network_flows','RPC dispatch and replicated update flows')]),
 ('07_api_reference','Symbol-level API reference',[
  ('01_modules','Module API records'),('02_classes_types','Classes, native types and inheritance'),
  ('03_functions_methods','Functions, methods and signatures'),('04_properties_descriptors','Properties, descriptors and fields'),
  ('05_constants_enums','Constants, enums and exported values'),('06_exceptions_errors','Exception types and error semantics')]),
 ('08_memory_diagnostics','Read-only memory and diagnostics',[
  ('01_stack_tracebacks','Tracebacks, stack frames and call context'),
  ('02_gc_object_inventory','GC-tracked Python objects and references'),
  ('03_object_graphs','Object ownership and reference relationships'),('04_memory_limits','Memory observations and bounded diagnostics')]),
 ('09_external_documentation','External documentation and references',[
  ('01_official_docs','Official engine and Python documentation'),('02_wargaming_docs','Wargaming/Lesta documentation and release notes'),
  ('03_community_references','Community documentation and source references'),('04_external_source_repositories','External source repositories and stubs')]),
 ('10_unknowns_coverage','Unknowns, failures and coverage',[
  ('01_unknown_symbols','Discovered but not understood symbols'),('02_unknown_formats','Unsupported resource formats'),
  ('03_failed_inspections','Inspection failures and retryable errors'),('04_signature_candidates','Signatures awaiting safe review'),
  ('05_coverage_gaps','Unreached namespaces, states and incomplete scans'),('06_hypotheses','Explicitly unverified hypotheses')])
]

def _u(value):
 try:
  t=unicode
 except NameError:
  t=str
 if value is None: return u''
 if isinstance(value,t): return value
 if isinstance(value,bytes): return value.decode('utf-8','replace')
 try: return t(value)
 except Exception: return t(repr(value))

def _hash(value):
 if not isinstance(value,bytes): value=_u(value).encode('utf-8','replace')
 return hashlib.sha1(value).hexdigest()

def _now():
 return datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')

def _atomic(path,payload,limit=MAX_FILE_BYTES):
 if len(payload)>limit: raise ValueError('Knowledge file exceeds 99 MiB: '+path)
 parent=os.path.dirname(path)
 if not os.path.isdir(parent): os.makedirs(parent)
 temp=path+'.building'
 with open(temp,'wb') as f:
  f.write(payload); f.flush()
  try: os.fsync(f.fileno())
  except Exception: pass
 backup=path+'.previous'
 if os.path.exists(backup): os.remove(backup)
 if os.path.exists(path): os.rename(path,backup)
 try:
  os.rename(temp,path)
  if os.path.exists(backup): os.remove(backup)
 except Exception:
  if os.path.exists(backup) and not os.path.exists(path): os.rename(backup,path)
  raise

def classify_module(name,path=''):
 n=_u(name).lower().strip('.'); p=_u(path).replace(chr(92),'/').lower()
 if n=='runtime.modules': return ('00_runtime_environment','03_loaded_modules')
 if n=='bigworld': return ('01_cpp_core','01_bigworld')
 if n=='resmgr': return ('01_cpp_core','02_resmgr_vfs')
 if n=='math': return ('01_cpp_core','03_math_types')
 if n in ('gui','_scaleform','_gfw','cohtml','pygui'): return ('01_cpp_core','04_gui_render')
 if n in ('wwise','soundgroups','keys'): return ('01_cpp_core','06_audio_input')
 if n.startswith(('_bw','_wg')): return ('01_cpp_core','07_native_extensions')
 if n.startswith(('scripts.entity_defs','entity_defs')) or p.endswith('.def'): return ('04_network_contracts','01_entity_definitions')
 if n.startswith(('skeletons','helpers.dependency')): return ('02_python_scripts','09_dependency_injection')
 if n.startswith(('gui','scaleform','gameface')): return ('02_python_scripts','04_gui')
 if n.startswith(('items','vehicle','tankmen','components')): return ('02_python_scripts','06_items_economy')
 if n.startswith(('account_helpers','avatar_helpers','inventory')): return ('02_python_scripts','07_account_services')
 if n.startswith(('messenger','event','player_events')): return ('02_python_scripts','08_messaging_events')
 if n.startswith(('helpers','common')): return ('02_python_scripts','10_shared_utilities')
 if n.startswith(('avatar','battle','arena')): return ('02_python_scripts','05_gameplay')
 if n in ('bwpersonality','client','bootcamp') or 'personality' in n: return ('02_python_scripts','01_bootstrap_lifecycle')
 if p.endswith(('.py','.pyc')): return ('02_python_scripts','11_other_packages')
 return ('02_python_scripts','02_packages_modules')

def classify_resource(path,extension=''):
 p=_u(path).replace(chr(92),'/').lower().lstrip('/')
 e=_u(extension).lower() or os.path.splitext(p)[1].lower()
 q='/'+p.strip('/')+'/'
 if e=='.def' or '/entity_defs/' in q: return ('04_network_contracts','01_entity_definitions')
 if e in ('.py','.pyc') or '/scripts/' in q: return ('02_python_scripts','02_packages_modules')
 if e in ('.pkg','.zip','.wotmod'): return ('03_data_resources','02_packages_archives')
 if '/vehicles/' in q or '/items/' in q: return ('03_data_resources','05_vehicles_items')
 if '/maps/' in q or '/spaces/' in q: return ('03_data_resources','06_maps_spaces')
 if e in ('.model','.visual_processed','.primitives_processed'): return ('03_data_resources','07_models_geometry')
 if e in ('.dds','.mfm','.hlsl','.vsh','.psh','.shader','.fx'): return ('03_data_resources','08_textures_materials')
 if '/gui/' in q or e in ('.swf','.html','.css','.js','.ttf','.otf'): return ('03_data_resources','09_gui_assets')
 if '/sound/' in q or '/audio/' in q or '/particles/' in q: return ('03_data_resources','10_audio_effects')
 if e in ('.xml','.xml_processed','.visual','.gui','.json','.ini','.txt'): return ('03_data_resources','03_xml_datasect')
 return ('03_data_resources','11_other_formats' if p else '01_vfs_namespace')

class KnowledgeTaxonomy(object):
 """Creates the directory tree and append-only, deduplicated, bounded topic JSONL catalogs."""
 def __init__(self,root,max_file_bytes=MAX_FILE_BYTES):
  self.root=os.path.abspath(root); self.limit=min(int(max_file_bytes),MAX_FILE_BYTES)
  self.shard_limit=min(SHARD_BYTES,self.limit); self.lock=threading.RLock()
  self.seen={}; self.shards={}; self.counts={}
  self.initialize()

 def topic_dir(self,d,t): return os.path.join(self.root,d,t)

 def initialize(self):
  tree=[]; names={}
  for did,dtitle,topics in DOMAINS:
   if not os.path.isdir(os.path.join(self.root,did)): os.makedirs(os.path.join(self.root,did))
   topic_rows=[]
   for tid,title in topics:
    folder=self.topic_dir(did,tid)
    if not os.path.isdir(folder): os.makedirs(folder)
    key=did+'/'+tid; names[key]=title
    self._load(key,folder)
    self._topic_metadata(did,tid,title)
    topic_rows.append({'id':tid,'title':title,'path':did+'/'+tid})
   tree.append({'id':did,'title':dtitle,'topics':topic_rows})
  index={'schema_version':1,'updated_utc':_now(),'max_file_bytes':self.limit,'domains':tree}
  index_dir=os.path.join(self.root,'_index')
  if not os.path.isdir(index_dir): os.makedirs(index_dir)
  _atomic(os.path.join(index_dir,'tree.json'),json.dumps(index,ensure_ascii=True,indent=2,sort_keys=True).encode('utf-8'),self.limit)
  lines=['# World of Tanks Client Knowledge Tree','','Top-down research taxonomy. Empty topics are research targets, not proof of absence.','',
         'Every individual JSON, Markdown and JSONL file is limited to 99 MiB.','']
  for did,dtitle,topics in DOMAINS:
   lines.extend(['## '+did+' — '+dtitle,''])
   for tid,title in topics: lines.append('- ['+tid+']('+did+'/'+tid+'/topic.md) — '+title)
   lines.append('')
  _atomic(os.path.join(index_dir,'tree_overview.md'),('\n'.join(lines)+'\n').encode('utf-8'),self.limit)

 def _load(self,key,folder):
  if key in self.seen:return
  meta={}
  mp=os.path.join(folder,'topic.json')
  if os.path.isfile(mp):
   try:
    with open(mp,'rb') as f: meta=json.loads(f.read(self.limit+1).decode('utf-8'))
   except Exception: meta={}
  shards=meta.get('jsonl_shards',[]) if isinstance(meta,dict) else []
  known={}; count=0
  for name in shards:
   if os.path.basename(_u(name))!=_u(name): continue
   path=os.path.join(folder,_u(name))
   if not os.path.isfile(path): continue
   with open(path,'rb') as f:
    for line in f:
     try:
      row=json.loads(line.decode('utf-8')); rid=_u(row.get('id'))
      if rid: known[rid]=_u(row.get('digest')); count+=1
     except Exception: continue
  self.seen[key]=known; self.shards[key]=list(shards); self.counts[key]=count

 def _topic_metadata(self,did,tid,title):
  key=did+'/'+tid; folder=self.topic_dir(did,tid)
  meta={'schema_version':1,'domain':did,'topic':tid,'title':title,
        'record_count':self.counts.get(key,0),'jsonl_shards':self.shards.get(key,[]),
        'max_file_bytes':self.limit,'updated_utc':_now()}
  _atomic(os.path.join(folder,'topic.json'),json.dumps(meta,ensure_ascii=True,indent=2,sort_keys=True).encode('utf-8'),self.limit)
  md='# '+title+'\n\n- Domain: '+did+'\n- Topic: '+tid+'\n- Indexed records: '+str(meta['record_count'])+'\n- JSONL shards: '+str(len(meta['jsonl_shards']))+'\n- Max file size: 99 MiB\n\nDetailed canonical artifacts are linked by records in the JSONL shards.\n'
  _atomic(os.path.join(folder,'topic.md'),md.encode('utf-8'),self.limit)

 def register(self,did,tid,record):
  valid=dict((d,dict((t,1) for t,_ in ts)) for d,_,ts in DOMAINS)
  if did not in valid or tid not in valid[did]: did,tid='10_unknowns_coverage','06_hypotheses'
  key=did+'/'+tid; folder=self.topic_dir(did,tid)
  with self.lock:
   self._load(key,folder); row=dict(record or {})
   row['domain']=did; row['topic']=tid; row['observed_utc']=_u(row.get('observed_utc') or _now())
   rid=_u(row.get('id') or _hash(json.dumps(row,ensure_ascii=True,sort_keys=True))); row['id']=rid
   stable=dict(row); stable.pop('observed_utc',None)
   digest=_hash(json.dumps(stable,ensure_ascii=True,sort_keys=True))
   if self.seen[key].get(rid)==digest:return False
   row['digest']=digest
   line=json.dumps(row,ensure_ascii=True,sort_keys=True,separators=(',',':')).encode('utf-8')+b'\n'
   if len(line)>self.limit: raise ValueError('Single taxonomy record exceeds 99 MiB')
   shards=self.shards[key]; name=shards[-1] if shards else 'records.0001.jsonl'
   path=os.path.join(folder,name)
   if os.path.isfile(path) and os.path.getsize(path)+len(line)>self.shard_limit:
    name='records.%04d.jsonl'%(len(shards)+1); path=os.path.join(folder,name)
   if name not in shards:shards.append(name)
   with open(path,'ab') as f:f.write(line);f.flush()
   self.seen[key][rid]=digest;self.counts[key]+=1
   title=dict((d,dict(ts)) for d,_,ts in DOMAINS)[did][tid]
   self._topic_metadata(did,tid,title)
   return True

 def register_module(self,name,item,artifact):
  did,tid=classify_module(name,item.get('path',''))
  return self.register(did,tid,{'id':'module:'+_hash(name),'kind':'runtime_module','name':_u(name),
   'source_path':_u(item.get('path')),'artifact':_u(artifact),
   'status':'partial' if item.get('truncated') else 'inspected',
   'symbol_count':len(item.get('objects',[]) or []),
   'relationship_count':len(item.get('relationships',[]) or []),
   'truncated':bool(item.get('truncated'))})

 def register_resource(self,path,extension,artifact,status='inspected',summary=''):
  did,tid=classify_resource(path,extension)
  return self.register(did,tid,{'id':'resource:'+_hash(path),'kind':'resource','path':_u(path),
   'extension':_u(extension),'artifact':_u(artifact),'status':_u(status),'summary':_u(summary)[:1200]})

 def register_vfs_batch(self,directory,entry_count,section_count,artifact,status='inspected',error=''):
  return self.register('03_data_resources','01_vfs_namespace',{'id':'vfs-directory:'+_hash(directory),
   'kind':'vfs_directory','path':_u(directory),'entry_count':int(entry_count or 0),
   'section_count':int(section_count or 0),'artifact':_u(artifact),'status':_u(status),'error':_u(error)[:1000]})

 def register_unknown(self,category,target,artifact,detail=''):
  return self.register('10_unknowns_coverage','01_unknown_symbols',{'id':'unknown:'+_hash(category+'|'+target),
   'kind':'unknown_or_failure','category':_u(category),'target':_u(target),
   'artifact':_u(artifact),'detail':_u(detail)[:1200],'status':'unresolved'})
