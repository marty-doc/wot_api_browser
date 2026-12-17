# objgraph runtime API

- Module: objgraph
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:53Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### objgraph

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "IS_INTERACTIVE", 
    "InstanceType", 
    "StringIO", 
    "_edge_label", 
    "_find_chain", 
    "_get_obj_type", 
    "_gradient", 
    "_is_identifier", 
    "_isinstance", 
    "_long_typename", 
    "_name_or_repr", 
    "_obj_label", 
    "_obj_node_id", 
    "_present_graph", 
    "_program_in_path", 
    "_quote", 
    "_safe_repr", 
    "_short_repr", 
    "_short_typename", 
    "_show_graph", 
    "absolute_import", 
    "at", 
    "at_addrs", 
    "by_type", 
    "codecs", 
    "collections", 
    "count", 
    "division", 
    "find_backref_chain", 
    "find_ref_chain", 
    "gc", 
    "get_leaking_objects", 
    "get_new_ids", 
    "growth", 
    "inspect", 
    "is_proper_module", 
    "iteritems", 
    "itertools", 
    "most_common_types", 
    "operator", 
    "os", 
    "print_function", 
    "re", 
    "show_backrefs", 
    "show_chain", 
    "show_growth", 
    "show_most_common_types", 
    "show_refs", 
    "subprocess", 
    "sys", 
    "tempfile", 
    "types", 
    "typestats"
  ]
}

### objgraph.IS_INTERACTIVE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### objgraph.InstanceType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

instance(class[, dict])

Create an instance without calling its __init__() method.
The class must be a classic class.
If present, dict must be a dictionary or None.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### objgraph.StringIO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "close", 
    "flush", 
    "getvalue", 
    "isatty", 
    "next", 
    "read", 
    "readline", 
    "readlines", 
    "seek", 
    "tell", 
    "truncate", 
    "write", 
    "writelines"
  ], 
  "bases": []
}

### objgraph.StringIO.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "objgraph.StringIO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.StringIO.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "objgraph.StringIO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.StringIO.getvalue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "objgraph.StringIO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.StringIO.isatty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "objgraph.StringIO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.StringIO.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "objgraph.StringIO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.StringIO.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "objgraph.StringIO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "n"
    ], 
    "code_flags": 67, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.StringIO.readline

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "objgraph.StringIO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "length"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.StringIO.readlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "objgraph.StringIO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sizehint"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.StringIO.seek

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "objgraph.StringIO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pos", 
      "mode"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.StringIO.tell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "objgraph.StringIO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.StringIO.truncate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "objgraph.StringIO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.StringIO.write

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "objgraph.StringIO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "s"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.StringIO.writelines

- Kind: method
- Signature: (self, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "objgraph.StringIO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iterable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/StringIO.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph._edge_label

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "source", 
      "target", 
      "shortnames"
    ], 
    "code_flags": 90179, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 1172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph._find_chain

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "obj", 
      "predicate", 
      "edge_func", 
      "max_depth", 
      "extra_ignore"
    ], 
    "code_flags": 90179, 
    "defaults": [
      "20", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph._get_obj_type

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 1098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph._gradient

- Kind: function
- Signature: (start_color, end_color, depth, max_depth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "start_color", 
      "end_color", 
      "depth", 
      "max_depth"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 1159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph._is_identifier

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

match(string[, pos[, endpos]]) --> match object or None.
    Matches zero or more characters at the beginning of the string

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "match(string[, pos[, endpos]]) --> match object or None.\n    Matches zero or more characters at the beginning of the string", 
    "kind": "native_callable"
  }
}

### objgraph._isinstance

- Kind: function
- Signature: (object, classinfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "object", 
      "classinfo"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph._long_typename

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 1109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph._name_or_repr

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 1126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph._obj_label

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "obj", 
      "extra_info", 
      "refcounts", 
      "shortnames"
    ], 
    "code_flags": 90179, 
    "defaults": [
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 1076, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph._obj_node_id

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 1072, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph._present_graph

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "dot_filename", 
      "filename"
    ], 
    "code_flags": 90179, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph._program_in_path

- Kind: function
- Signature: (program)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "program"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 1213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph._quote

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "s"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 1094, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph._safe_repr

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 1119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph._short_repr

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 1138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph._short_typename

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 1105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph._show_graph

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 14, 
    "argument_names": [
      "objs", 
      "edge_func", 
      "swap_source_target", 
      "max_depth", 
      "extra_ignore", 
      "filter", 
      "too_many", 
      "highlight", 
      "filename", 
      "extra_info", 
      "refcounts", 
      "shortnames", 
      "output", 
      "cull_func"
    ], 
    "code_flags": 90179, 
    "defaults": [
      "3", 
      "<default:__builtin__.tuple>", 
      "", 
      "10", 
      "", 
      "", 
      "", 
      "False", 
      "True", 
      "", 
      ""
    ], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.at

- Kind: function
- Signature: (addr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "addr"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.at_addrs

- Kind: function
- Signature: (address_set)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "address_set"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.by_type

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "typename", 
      "objects"
    ], 
    "code_flags": 90179, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.count

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "typename", 
      "objects"
    ], 
    "code_flags": 90115, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.find_backref_chain

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "obj", 
      "predicate", 
      "max_depth", 
      "extra_ignore"
    ], 
    "code_flags": 90179, 
    "defaults": [
      "20", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.find_ref_chain

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "obj", 
      "predicate", 
      "max_depth", 
      "extra_ignore"
    ], 
    "code_flags": 90179, 
    "defaults": [
      "20", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.get_leaking_objects

- Kind: function
- Signature: (objects=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "objects"
    ], 
    "code_flags": 90179, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.get_new_ids

- Kind: function
- Signature: (skip_update=False, limit=10, sortby=deltas, shortnames=, file=, _state={})
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "skip_update", 
      "limit", 
      "sortby", 
      "shortnames", 
      "file", 
      "_state"
    ], 
    "code_flags": 90179, 
    "defaults": [
      "False", 
      "10", 
      "deltas", 
      "", 
      "", 
      "<default:__builtin__.dict>"
    ], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.growth

- Kind: function
- Signature: (limit=10, peak_stats={}, shortnames=True, filter=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "limit", 
      "peak_stats", 
      "shortnames", 
      "filter"
    ], 
    "code_flags": 90179, 
    "defaults": [
      "10", 
      "<default:__builtin__.dict>", 
      "True", 
      ""
    ], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.is_proper_module

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 836, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.most_common_types

- Kind: function
- Signature: (limit=10, objects=, shortnames=True, filter=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "limit", 
      "objects", 
      "shortnames", 
      "filter"
    ], 
    "code_flags": 90179, 
    "defaults": [
      "10", 
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.show_backrefs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 11, 
    "argument_names": [
      "objs", 
      "max_depth", 
      "extra_ignore", 
      "filter", 
      "too_many", 
      "highlight", 
      "filename", 
      "extra_info", 
      "refcounts", 
      "shortnames", 
      "output"
    ], 
    "code_flags": 90179, 
    "defaults": [
      "3", 
      "<default:__builtin__.tuple>", 
      "", 
      "10", 
      "", 
      "", 
      "", 
      "False", 
      "True", 
      ""
    ], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.show_chain

- Kind: function
- Signature: (*chains, **kw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90191, 
    "defaults": [], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### objgraph.show_growth

- Kind: function
- Signature: (limit=10, peak_stats=, shortnames=True, file=, filter=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "limit", 
      "peak_stats", 
      "shortnames", 
      "file", 
      "filter"
    ], 
    "code_flags": 90179, 
    "defaults": [
      "10", 
      "", 
      "True", 
      "", 
      ""
    ], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.show_most_common_types

- Kind: function
- Signature: (limit=10, objects=, shortnames=True, file=, filter=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "limit", 
      "objects", 
      "shortnames", 
      "file", 
      "filter"
    ], 
    "code_flags": 90179, 
    "defaults": [
      "10", 
      "", 
      "True", 
      "", 
      ""
    ], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.show_refs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 11, 
    "argument_names": [
      "objs", 
      "max_depth", 
      "extra_ignore", 
      "filter", 
      "too_many", 
      "highlight", 
      "filename", 
      "extra_info", 
      "refcounts", 
      "shortnames", 
      "output"
    ], 
    "code_flags": 90179, 
    "defaults": [
      "3", 
      "<default:__builtin__.tuple>", 
      "", 
      "10", 
      "", 
      "", 
      "", 
      "False", 
      "True", 
      ""
    ], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### objgraph.typestats

- Kind: function
- Signature: (objects=, shortnames=True, filter=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "objects", 
      "shortnames", 
      "filter"
    ], 
    "code_flags": 90179, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/common/objgraph.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- objgraph.InstanceType — INHERITS → __builtin__.object (Runtime class __bases__)
- objgraph.StringIO — DECLARES_METHOD → objgraph.StringIO.close (Runtime class dictionary)
- objgraph.StringIO — DECLARES_METHOD → objgraph.StringIO.flush (Runtime class dictionary)
- objgraph.StringIO — DECLARES_METHOD → objgraph.StringIO.getvalue (Runtime class dictionary)
- objgraph.StringIO — DECLARES_METHOD → objgraph.StringIO.isatty (Runtime class dictionary)
- objgraph.StringIO — DECLARES_METHOD → objgraph.StringIO.next (Runtime class dictionary)
- objgraph.StringIO — DECLARES_METHOD → objgraph.StringIO.read (Runtime class dictionary)
- objgraph.StringIO — DECLARES_METHOD → objgraph.StringIO.readline (Runtime class dictionary)
- objgraph.StringIO — DECLARES_METHOD → objgraph.StringIO.readlines (Runtime class dictionary)
- objgraph.StringIO — DECLARES_METHOD → objgraph.StringIO.seek (Runtime class dictionary)
- objgraph.StringIO — DECLARES_METHOD → objgraph.StringIO.tell (Runtime class dictionary)
- objgraph.StringIO — DECLARES_METHOD → objgraph.StringIO.truncate (Runtime class dictionary)
- objgraph.StringIO — DECLARES_METHOD → objgraph.StringIO.write (Runtime class dictionary)
- objgraph.StringIO — DECLARES_METHOD → objgraph.StringIO.writelines (Runtime class dictionary)
- objgraph — IMPORTS → codecs (Runtime module namespace reference)
- objgraph — IMPORTS → collections (Runtime module namespace reference)
- objgraph — IMPORTS → gc (Runtime module namespace reference)
- objgraph — IMPORTS → inspect (Runtime module namespace reference)
- objgraph — IMPORTS → itertools (Runtime module namespace reference)
- objgraph — IMPORTS → operator (Runtime module namespace reference)
- objgraph — IMPORTS → os (Runtime module namespace reference)
- objgraph — IMPORTS → re (Runtime module namespace reference)
- objgraph — IMPORTS → subprocess (Runtime module namespace reference)
- objgraph — IMPORTS → sys (Runtime module namespace reference)
- objgraph — IMPORTS → tempfile (Runtime module namespace reference)
- objgraph — IMPORTS → types (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:08:53Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 26 relationships.
