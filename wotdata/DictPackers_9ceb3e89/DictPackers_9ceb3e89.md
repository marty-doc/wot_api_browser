# DictPackers runtime API

- Module: DictPackers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:05Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### DictPackers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "DeltaPacker", 
    "DictPacker", 
    "LOG_ERROR", 
    "MergeDictPacker", 
    "Meta", 
    "SimpleDictPacker", 
    "ValueReplayPacker", 
    "absolute_import", 
    "basestring", 
    "copy", 
    "crc32", 
    "getMutability", 
    "partial", 
    "roundToInt", 
    "round_py2_style_int", 
    "viewitems", 
    "xrange"
  ]
}

### DictPackers.DeltaPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "pack", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DictPackers.DeltaPacker.pack

- Kind: method
- Signature: (self, seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.DeltaPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seq"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DictPackers.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.DeltaPacker.unpack

- Kind: method
- Signature: (self, seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.DeltaPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seq"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DictPackers.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.DictPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "checksum", 
    "getChecksum", 
    "getDefaultValue", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DictPackers.DictPacker.checksum

- Kind: method
- Signature: (metaData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.DictPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "metaData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DictPackers.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.DictPacker.getChecksum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.DictPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DictPackers.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.DictPacker.getDefaultValue

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.DictPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DictPackers.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.DictPacker.pack

- Kind: method
- Signature: (self, dataDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.DictPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DictPackers.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.DictPacker.unpack

- Kind: method
- Signature: (self, dataList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.DictPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DictPackers.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### DictPackers.MergeDictPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "merge", 
    "meta", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DictPackers.MergeDictPacker.merge

- Kind: method
- Signature: (self, pack)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.MergeDictPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pack"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DictPackers.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.MergeDictPacker.meta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.MergeDictPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DictPackers.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.MergeDictPacker.pack

- Kind: method
- Signature: (self, dataDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.MergeDictPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DictPackers.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.MergeDictPacker.unpack

- Kind: method
- Signature: (self, dataList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.MergeDictPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DictPackers.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.Meta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_Meta__initDefaults", 
    "defaults", 
    "getDataByName", 
    "getDefaultValue", 
    "getDefaultValueByName", 
    "indexOf", 
    "meta", 
    "nameOf", 
    "names"
  ], 
  "bases": [
    "DictPackers.DictPacker"
  ]
}

### DictPackers.Meta._Meta__initDefaults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DictPackers.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.Meta.defaults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DictPackers.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.Meta.getDataByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.Meta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DictPackers.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.Meta.getDefaultValue

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.Meta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DictPackers.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.Meta.getDefaultValueByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.Meta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DictPackers.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.Meta.indexOf

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.Meta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DictPackers.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.Meta.meta

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.Meta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DictPackers.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.Meta.nameOf

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.Meta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DictPackers.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.Meta.names

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DictPackers.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.SimpleDictPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "pack", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DictPackers.SimpleDictPacker.pack

- Kind: method
- Signature: (self, dataDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.SimpleDictPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DictPackers.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.SimpleDictPacker.unpack

- Kind: method
- Signature: (self, dataList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.SimpleDictPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DictPackers.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.ValueReplayPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "pack", 
    "unpack"
  ], 
  "bases": []
}

### DictPackers.ValueReplayPacker.pack

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.ValueReplayPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DictPackers.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.ValueReplayPacker.unpack

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.ValueReplayPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DictPackers.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### DictPackers.crc32

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

(data, oldcrc = 0) -> newcrc. Compute CRC-32 incrementally

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "(data, oldcrc = 0) -> newcrc. Compute CRC-32 incrementally", 
    "kind": "native_callable"
  }
}

### DictPackers.getMutability

- Kind: function
- Signature: (transportType, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "transportType", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DictPackers.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DictPackers.roundToInt

- Kind: function
- Signature: (val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "val"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/DictPackers.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.round_py2_style_int

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DictPackers.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### DictPackers.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- DictPackers.DeltaPacker — DECLARES_METHOD → DictPackers.DeltaPacker.pack (Runtime class dictionary)
- DictPackers.DeltaPacker — DECLARES_METHOD → DictPackers.DeltaPacker.unpack (Runtime class dictionary)
- DictPackers.DeltaPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- DictPackers.DictPacker — DECLARES_METHOD → DictPackers.DictPacker.checksum (Runtime class dictionary)
- DictPackers.DictPacker — DECLARES_METHOD → DictPackers.DictPacker.getChecksum (Runtime class dictionary)
- DictPackers.DictPacker — DECLARES_METHOD → DictPackers.DictPacker.getDefaultValue (Runtime class dictionary)
- DictPackers.DictPacker — DECLARES_METHOD → DictPackers.DictPacker.pack (Runtime class dictionary)
- DictPackers.DictPacker — DECLARES_METHOD → DictPackers.DictPacker.unpack (Runtime class dictionary)
- DictPackers.DictPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- DictPackers.MergeDictPacker — DECLARES_METHOD → DictPackers.MergeDictPacker.merge (Runtime class dictionary)
- DictPackers.MergeDictPacker — DECLARES_METHOD → DictPackers.MergeDictPacker.meta (Runtime class dictionary)
- DictPackers.MergeDictPacker — DECLARES_METHOD → DictPackers.MergeDictPacker.pack (Runtime class dictionary)
- DictPackers.MergeDictPacker — DECLARES_METHOD → DictPackers.MergeDictPacker.unpack (Runtime class dictionary)
- DictPackers.MergeDictPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- DictPackers.Meta — DECLARES_METHOD → DictPackers.Meta._Meta__initDefaults (Runtime class dictionary)
- DictPackers.Meta — DECLARES_METHOD → DictPackers.Meta.defaults (Runtime class dictionary)
- DictPackers.Meta — DECLARES_METHOD → DictPackers.Meta.getDataByName (Runtime class dictionary)
- DictPackers.Meta — DECLARES_METHOD → DictPackers.Meta.getDefaultValue (Runtime class dictionary)
- DictPackers.Meta — DECLARES_METHOD → DictPackers.Meta.getDefaultValueByName (Runtime class dictionary)
- DictPackers.Meta — DECLARES_METHOD → DictPackers.Meta.indexOf (Runtime class dictionary)
- DictPackers.Meta — DECLARES_METHOD → DictPackers.Meta.meta (Runtime class dictionary)
- DictPackers.Meta — DECLARES_METHOD → DictPackers.Meta.nameOf (Runtime class dictionary)
- DictPackers.Meta — DECLARES_METHOD → DictPackers.Meta.names (Runtime class dictionary)
- DictPackers.Meta — INHERITS → DictPackers.DictPacker (Runtime class __bases__)
- DictPackers.SimpleDictPacker — DECLARES_METHOD → DictPackers.SimpleDictPacker.pack (Runtime class dictionary)
- DictPackers.SimpleDictPacker — DECLARES_METHOD → DictPackers.SimpleDictPacker.unpack (Runtime class dictionary)
- DictPackers.SimpleDictPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- DictPackers.ValueReplayPacker — DECLARES_METHOD → DictPackers.ValueReplayPacker.pack (Runtime class dictionary)
- DictPackers.ValueReplayPacker — DECLARES_METHOD → DictPackers.ValueReplayPacker.unpack (Runtime class dictionary)
- DictPackers.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- DictPackers.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- DictPackers.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- DictPackers — IMPORTS → copy (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:05Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 33 relationships.
