# -*- coding: utf-8 -*-
"""Standalone BigWorld PackedSection worker for .visual_processed. Python 2.7 / 3.x."""
from __future__ import print_function
import os, sys, json, base64, struct, traceback, tempfile

EXPECTED_EXTENSION = ".visual_processed"
MAGIC = 0x62A14E45
TYPE_SECTION, TYPE_STRING, TYPE_INT, TYPE_FLOAT, TYPE_BOOL, TYPE_BLOB = 0, 1, 2, 3, 4, 5
MAX_DEPTH, MAX_NODES = 256, 1000000

try:
    text_type = unicode
except NameError:
    text_type = str

def _b64(raw):
    value = base64.b64encode(raw)
    return value.decode("ascii") if not isinstance(value, text_type) else value

def _unb64(value):
    if not value:
        return b""
    if not isinstance(value, bytes):
        value = value.encode("ascii")
    return base64.b64decode(value)

def _text(raw):
    try:
        return raw.decode("utf-8")
    except Exception:
        return raw.decode("latin1")

def _line(value):
    value = text_type(value).replace("\\", "\\\\")
    return value.replace("\r", "\\r").replace("\n", "\\n").replace("\t", "\\t")

def _unline(value):
    value = text_type(value)
    output = []
    index = 0
    escapes = {"r":"\r", "n":"\n", "t":"\t", "\\":"\\"}
    while index < len(value):
        if value[index] == "\\" and index + 1 < len(value) and value[index + 1] in escapes:
            output.append(escapes[value[index + 1]])
            index += 2
        else:
            output.append(value[index])
            index += 1
    return text_type("").join(output)

def _value(type_id, raw):
    kind = "unknown"
    value = _line(_text(raw))
    if type_id == TYPE_STRING:
        kind, value = "string", _line(_text(raw))
    elif type_id == TYPE_INT and len(raw) in (0, 1, 2, 4, 8):
        kind = "int"
        fmt = {1:"<b", 2:"<h", 4:"<i", 8:"<q"}.get(len(raw))
        value = "0" if not raw else str(struct.unpack(fmt, raw)[0])
    elif type_id == TYPE_FLOAT and len(raw) in (4, 8, 12, 16, 48):
        kind = "float"
        vals = struct.unpack("<" + "f" * (len(raw)//4), raw)
        value = " ".join("%.9g" % x for x in vals)
    elif type_id == TYPE_BOOL and len(raw) in (0, 1):
        kind, value = "bool", ("false" if not raw or raw == b"\x00" else "true")
    elif type_id == TYPE_BLOB:
        kind, value = "blob", _b64(raw)
    return {"type":kind, "type_id":int(type_id), "value":value,
            "value_display":value, "original_value":value, "raw_base64":_b64(raw)}

class PackedSectionDecoder(object):
    def __init__(self, data):
        self.data = data
        self.strings = []
        self.nodes = 0
        self.layout = "HI"

    def _strings(self):
        pos, total = 5, 0
        while pos < len(self.data):
            end = self.data.find(b"\x00", pos)
            if end < 0:
                raise ValueError("PackedSection string table is unterminated")
            if end == pos:
                return end + 1
            total += end - pos + 1
            if total > 64 * 1024 * 1024:
                raise ValueError("PackedSection string table exceeds limit")
            self.strings.append(_text(self.data[pos:end]))
            pos = end + 1
        raise ValueError("PackedSection string table terminator is missing")

    def _node(self, offset, limit, depth):
        if depth > MAX_DEPTH:
            raise ValueError("PackedSection nesting depth limit exceeded")
        self.nodes += 1
        if self.nodes > MAX_NODES:
            raise ValueError("PackedSection node count limit exceeded")
        if offset < 0 or offset + 6 > limit or limit > len(self.data):
            raise ValueError("PackedSection node header is out of bounds")
        count, desc = struct.unpack_from("<HI", self.data, offset)
        own_type, own_len = (desc >> 28) & 15, desc & 0x0fffffff
        records = offset + 6
        payload = records + count * 6
        if payload + own_len > limit:
            raise ValueError("PackedSection own value exceeds parent boundary")
        node = {"name":"root", "node_kind":"section", "type":"section",
                "type_id":0, "children":[]}
        if own_type != TYPE_SECTION or own_len:
            node["self_value"] = _value(own_type, self.data[payload:payload+own_len])
        cursor, previous = payload + own_len, own_len
        for i in range(count):
            ro = records + i * 6
            if self.layout == "HI":
                name_index, child_desc = struct.unpack_from("<HI", self.data, ro)
            else:
                child_desc, name_index = struct.unpack_from("<IH", self.data, ro)
            child_type, relative_end = (child_desc >> 28) & 15, child_desc & 0x0fffffff
            if name_index >= len(self.strings) or relative_end < previous:
                raise ValueError("PackedSection child name/offset is invalid")
            child_end = payload + relative_end
            if child_end < cursor or child_end > limit:
                raise ValueError("PackedSection child payload is outside parent")
            name = self.strings[name_index]
            if child_type == TYPE_SECTION:
                child, consumed = self._node(cursor, child_end, depth + 1)
                if consumed != child_end:
                    raise ValueError("PackedSection nested section size mismatch")
                child["name"] = name
            else:
                v = _value(child_type, self.data[cursor:child_end])
                child = {"name":name, "node_kind":"value"}
                child.update(v)
            node["children"].append(child)
            cursor, previous = child_end, relative_end
        return node, cursor

    def decode(self):
        if len(self.data) < 11:
            raise ValueError("File is too small for PackedSection")
        magic, version = struct.unpack_from("<IB", self.data, 0)
        if magic != MAGIC or version != 0:
            raise ValueError("Invalid PackedSection magic/version")
        root_offset = self._strings()
        failures = []
        for layout in ("HI", "IH"):
            self.layout, self.nodes = layout, 0
            try:
                root, end = self._node(root_offset, len(self.data), 0)
                trailing = self.data[end:]
                if trailing.strip(b"\x00"):
                    raise ValueError("Unexpected non-zero trailing bytes")
                if trailing:
                    root["trailing_base64"] = _b64(trailing)
                return {"format":"BigWorldPackedSection", "format_version":version,
                        "magic":"0x%08X" % magic, "record_layout":layout,
                        "resource_extension":EXPECTED_EXTENSION,
                        "source_size":len(self.data), "root":root}
            except Exception as exc:
                failures.append("%s: %s" % (layout, exc))
        raise ValueError("Unable to parse PackedSection: " + "; ".join(failures))

def _display_bytes(value):
    return _unline(value).encode("utf-8")

def _value_bytes(obj, warnings):
    kind = obj.get("type", "unknown")
    type_id = int(obj.get("type_id", -1))
    value = obj.get("value", "")
    if obj.get("original_value", None) is not None and value == obj.get("original_value"):
        return type_id, _unb64(obj.get("raw_base64", ""))
    if kind == "string" or type_id == TYPE_STRING:
        return TYPE_STRING, _display_bytes(value)
    if kind == "int" or type_id == TYPE_INT:
        n = int(value)
        for fmt, low, high in (("<b",-128,127),("<h",-32768,32767),("<i",-2147483648,2147483647),("<q",-(1<<63),(1<<63)-1)):
            if low <= n <= high:
                return TYPE_INT, struct.pack(fmt,n)
        raise ValueError("Integer is outside signed 64-bit range")
    if kind == "float" or type_id == TYPE_FLOAT:
        vals = [float(x) for x in text_type(value).split()]
        return TYPE_FLOAT, struct.pack("<" + "f"*len(vals), *vals)
    if kind == "bool" or type_id == TYPE_BOOL:
        v = text_type(value).lower()
        if v not in ("true","false","1","0"):
            raise ValueError("Boolean must be true or false")
        return TYPE_BOOL, b"\x01" if v in ("true","1") else b"\x00"
    if kind == "blob" or type_id == TYPE_BLOB:
        return TYPE_BLOB, _unb64(value)
    if type_id < 0 or type_id > 15 or type_id == TYPE_SECTION:
        raise ValueError("Unknown value has invalid type id")
    warnings.append("Edited UNKNOWN value encoded as UTF-8 bytes; its binary semantics remain unknown.")
    return type_id, _display_bytes(value)

def encode_document(doc):
    if doc.get("format") != "BigWorldPackedSection":
        raise ValueError("JSON is not a BigWorldPackedSection document")
    layout = doc.get("record_layout", "HI")
    if layout not in ("HI","IH"):
        raise ValueError("Unsupported child record layout")
    names, indexes, warnings = [], {}, []
    def name_index(name):
        if name not in indexes:
            indexes[name] = len(names)
            names.append(name.encode("utf-8"))
        return indexes[name]
    def serialize(node, depth=0):
        if depth > MAX_DEPTH:
            raise ValueError("PackedSection nesting depth limit exceeded")
        children = node.get("children", [])
        own = node.get("self_value")
        own_type, own_raw = (TYPE_SECTION,b"") if own is None else _value_bytes(own,warnings)
        records, payloads, total = [], [own_raw], len(own_raw)
        for child in children:
            idx = name_index(text_type(child.get("name","")))
            if child.get("node_kind") == "value":
                ctype, craw = _value_bytes(child,warnings)
            else:
                ctype, craw = TYPE_SECTION, serialize(child,depth+1)
            total += len(craw)
            if total > 0x0fffffff:
                raise ValueError("PackedSection node exceeds descriptor range")
            desc = (ctype << 28) | total
            records.append(struct.pack("<HI",idx,desc) if layout=="HI" else struct.pack("<IH",desc,idx))
            payloads.append(craw)
        if len(children) > 65535:
            raise ValueError("Too many children in PackedSection node")
        return struct.pack("<HI",len(children),(own_type<<28)|len(own_raw)) + b"".join(records) + b"".join(payloads)
    root = serialize(doc["root"])
    table = b"".join(x+b"\x00" for x in names) + b"\x00"
    trailing = _unb64(doc["root"].get("trailing_base64", ""))
    return struct.pack("<IB",MAGIC,0) + table + root + trailing, warnings

def _atomic_write(path, data):
    folder = os.path.dirname(os.path.abspath(path))
    if not os.path.isdir(folder):
        os.makedirs(folder)
    fd, temp = tempfile.mkstemp(prefix=".bw_worker_", dir=folder)
    try:
        f = os.fdopen(fd,"wb")
        try:
            f.write(data)
            f.flush()
        finally:
            f.close()
        if os.path.exists(path):
            os.remove(path)
        os.rename(temp,path)
    except Exception:
        try: os.remove(temp)
        except Exception: pass
        raise

def run_worker(request):
    op = text_type(request.get("operation","")).lower()
    src, dst = request.get("input_path"), request.get("output_path")
    result = {"status":"error","operation":op,"input_path":src,"output_path":dst,
              "code":"WORKER_ERROR","message":"","warnings":[],"details":{}}
    try:
        if op not in ("decode","encode","check","analyze","roundtrip"):
            raise ValueError("Unsupported operation: %s" % op)
        if not src or not os.path.isfile(src):
            raise ValueError("Input file does not exist")
        if op != "encode" and not (
                src.lower().endswith(EXPECTED_EXTENSION) or
                (src.lower().endswith(".json") and op in ("check", "analyze", "roundtrip"))):
            raise ValueError("This worker accepts only %s resources or matching typed JSON" % EXPECTED_EXTENSION)
        if op == "encode":
            with open(src,"r") as f: doc = json.load(f)
            if doc.get("resource_extension") not in (None,EXPECTED_EXTENSION):
                raise ValueError("Typed JSON belongs to another resource type")
            raw, warns = encode_document(doc)
            if not dst: dst = os.path.splitext(src)[0] + "_encoded" + EXPECTED_EXTENSION
            if os.path.abspath(dst) == os.path.abspath(src):
                raise ValueError("Output path must not overwrite the input file")
            _atomic_write(dst,raw)
            result.update({"status":"success","code":"OK","message":"PackedSection encoded",
                           "warnings":warns,"details":{"output_size":len(raw)}})
        else:
            source_is_json = src.lower().endswith(".json")
            if source_is_json:
                with open(src,"r") as f: doc = json.load(f)
                if doc.get("resource_extension") not in (None,EXPECTED_EXTENSION):
                    raise ValueError("Typed JSON belongs to another resource type")
                raw,warns = encode_document(doc)
                if op == "decode":
                    raise ValueError("Input is already typed JSON; use check, analyze or encode")
            else:
                if not src.lower().endswith(EXPECTED_EXTENSION):
                    raise ValueError("This worker accepts only %s resources" % EXPECTED_EXTENSION)
                with open(src,"rb") as f: raw = f.read()
                doc = PackedSectionDecoder(raw).decode()
                warns = []
            count = 0
            stack = [doc["root"]]
            while stack:
                n = stack.pop(); count += 1; stack.extend(n.get("children",[]))
            details = {"node_count":count,"record_layout":doc.get("record_layout"),
                       "source_size":len(raw),"format":doc.get("format"),
                       "typed_json_input":source_is_json}
            if op == "decode":
                if not dst: dst = src + ".json"
                if os.path.abspath(dst) == os.path.abspath(src):
                    raise ValueError("Output path must not overwrite the input file")
                with open(dst,"w") as f: json.dump(doc,f,ensure_ascii=True,indent=2)
                details["decoded_size"] = os.path.getsize(dst)
                result.update({"status":"success","code":"OK","message":"Decoded to typed JSON",
                               "details":details})
            elif op == "roundtrip":
                encoded,warns = encode_document(doc)
                if not dst: dst = src + ".roundtrip"
                if os.path.abspath(dst) == os.path.abspath(src):
                    raise ValueError("Output path must not overwrite the input file")
                _atomic_write(dst,encoded)
                again = PackedSectionDecoder(encoded).decode()
                result.update({"status":"success" if again["root"]==doc["root"] else "error",
                               "code":"OK" if again["root"]==doc["root"] else "ROUNDTRIP_MISMATCH",
                               "message":"Semantic PackedSection round-trip completed",
                               "warnings":warns,
                               "details":{"semantic_equal":again["root"]==doc["root"],
                                          "byte_identical":None if source_is_json else raw==encoded,
                                          "source_size":len(raw),"output_size":len(encoded),
                                          "record_layout":doc["record_layout"],
                                          "typed_json_input":source_is_json}})
            else:
                result.update({"status":"success","code":"OK","message":"PackedSection validation passed",
                               "warnings":warns,"details":details})
        result["output_path"] = dst
    except Exception as exc:
        result.update({"status":"error","code":"WORKER_ERROR","message":text_type(exc),
                       "details":{"traceback":traceback.format_exc()}})
    return result

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv == ["--stdio"]:
        try: request = json.loads(sys.stdin.read() or "{}")
        except Exception as exc: request = {"operation":"invalid","input_path":None}
        result = run_worker(request)
        sys.stdout.write(json.dumps(result,ensure_ascii=True) + "\n")
        return 0 if result["status"]=="success" else 2
    if len(argv)<2:
        print("Usage: %s decode|encode|check|analyze|roundtrip INPUT [OUTPUT]" % os.path.basename(__file__))
        return 1
    result = run_worker({"operation":argv[0],"input_path":argv[1],
                         "output_path":argv[2] if len(argv)>2 else None})
    print(json.dumps(result,ensure_ascii=True,indent=2))
    return 0 if result["status"]=="success" else 2

if __name__ == "__main__":
    sys.exit(main())
