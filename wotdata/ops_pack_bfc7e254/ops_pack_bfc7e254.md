# ops_pack runtime API

- Module: ops_pack
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:08Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### ops_pack

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "MAX_PASCAL_STRING_LEN", 
    "OpsPacker", 
    "OpsUnpacker", 
    "SoftException", 
    "absolute_import", 
    "initOpsFormatDef", 
    "iteritems", 
    "packPascalString", 
    "struct", 
    "truncate_utf8", 
    "unicode", 
    "unpackPascalString", 
    "xrange"
  ]
}

### ops_pack.MAX_PASCAL_STRING_LEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### ops_pack.OpsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_appendOp", 
    "_getOpPack", 
    "popPackedOps", 
    "storeOp"
  ], 
  "bases": []
}

### ops_pack.OpsPacker._appendOp

- Kind: method
- Signature: (self, op, packedArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ops_pack.OpsPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "op", 
      "packedArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ops_pack.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ops_pack.OpsPacker._getOpPack

- Kind: method
- Signature: (self, op, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ops_pack.OpsPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "op"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/ops_pack.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### ops_pack.OpsPacker.popPackedOps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ops_pack.OpsPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ops_pack.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ops_pack.OpsPacker.storeOp

- Kind: method
- Signature: (self, op, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ops_pack.OpsPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "op"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/ops_pack.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### ops_pack.OpsUnpacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_appendOp", 
    "_onUnpackedOp", 
    "storeOp", 
    "unpackOps"
  ], 
  "bases": []
}

### ops_pack.OpsUnpacker._appendOp

- Kind: method
- Signature: (self, op, packedArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ops_pack.OpsUnpacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "op", 
      "packedArgs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ops_pack.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ops_pack.OpsUnpacker._onUnpackedOp

- Kind: method
- Signature: (self, opCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ops_pack.OpsUnpacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "opCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ops_pack.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ops_pack.OpsUnpacker.storeOp

- Kind: method
- Signature: (self, op, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ops_pack.OpsUnpacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "op"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/ops_pack.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### ops_pack.OpsUnpacker.unpackOps

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ops_pack.OpsUnpacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "packedOps"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/ops_pack.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ops_pack.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### ops_pack.initOpsFormatDef

- Kind: function
- Signature: (opsFormatDefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "opsFormatDefs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ops_pack.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ops_pack.iteritems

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
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### ops_pack.packPascalString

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ops_pack.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ops_pack.truncate_utf8

- Kind: function
- Signature: (utf8str, maxbytes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "utf8str", 
      "maxbytes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/external_strings_utils.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ops_pack.unicode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

### ops_pack.unpackPascalString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bufferString", 
      "offset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/ops_pack.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ops_pack.xrange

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

- ops_pack.OpsPacker — DECLARES_METHOD → ops_pack.OpsPacker._appendOp (Runtime class dictionary)
- ops_pack.OpsPacker — DECLARES_METHOD → ops_pack.OpsPacker._getOpPack (Runtime class dictionary)
- ops_pack.OpsPacker — DECLARES_METHOD → ops_pack.OpsPacker.popPackedOps (Runtime class dictionary)
- ops_pack.OpsPacker — DECLARES_METHOD → ops_pack.OpsPacker.storeOp (Runtime class dictionary)
- ops_pack.OpsUnpacker — DECLARES_METHOD → ops_pack.OpsUnpacker._appendOp (Runtime class dictionary)
- ops_pack.OpsUnpacker — DECLARES_METHOD → ops_pack.OpsUnpacker._onUnpackedOp (Runtime class dictionary)
- ops_pack.OpsUnpacker — DECLARES_METHOD → ops_pack.OpsUnpacker.storeOp (Runtime class dictionary)
- ops_pack.OpsUnpacker — DECLARES_METHOD → ops_pack.OpsUnpacker.unpackOps (Runtime class dictionary)
- ops_pack.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- ops_pack.unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- ops_pack.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- ops_pack — IMPORTS → struct (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:08Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 12 relationships.
