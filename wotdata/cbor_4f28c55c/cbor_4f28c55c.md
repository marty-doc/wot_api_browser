# cbor runtime API

- Module: cbor
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:13Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### cbor

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ClassTag", 
    "Tag", 
    "TagMapper", 
    "UnknownTagException", 
    "VERSION", 
    "cbor", 
    "dump", 
    "dumps", 
    "load", 
    "loads", 
    "tagmap"
  ]
}

### cbor.ClassTag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### cbor.Tag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### cbor.TagMapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "decode", 
    "dump", 
    "dumps", 
    "encode", 
    "load", 
    "loads"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cbor.TagMapper.decode

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cbor.TagMapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/cbor-1.0.0/cbor/tagmap.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cbor.TagMapper.dump

- Kind: method
- Signature: (self, obj, fp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cbor.TagMapper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "obj", 
      "fp"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/cbor-1.0.0/cbor/tagmap.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cbor.TagMapper.dumps

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cbor.TagMapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/cbor-1.0.0/cbor/tagmap.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cbor.TagMapper.encode

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cbor.TagMapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "obj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/cbor-1.0.0/cbor/tagmap.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cbor.TagMapper.load

- Kind: method
- Signature: (self, fp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cbor.TagMapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fp"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/cbor-1.0.0/cbor/tagmap.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cbor.TagMapper.loads

- Kind: method
- Signature: (self, blob)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cbor.TagMapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "blob"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/cbor-1.0.0/cbor/tagmap.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cbor.UnknownTagException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.BaseException"
  ]
}

### cbor.dump

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "obj", 
      "fp", 
      "sort_keys"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/site-packages/cbor-1.0.0/cbor/cbor.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cbor.dumps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ob", 
      "sort_keys"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/site-packages/cbor-1.0.0/cbor/cbor.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cbor.load

- Kind: function
- Signature: (fp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fp"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/cbor-1.0.0/cbor/cbor.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cbor.loads

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/cbor-1.0.0/cbor/cbor.py", 
    "first_line": 257, 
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

- cbor.ClassTag — INHERITS → __builtin__.object (Runtime class __bases__)
- cbor.TagMapper — DECLARES_METHOD → cbor.TagMapper.decode (Runtime class dictionary)
- cbor.TagMapper — DECLARES_METHOD → cbor.TagMapper.dump (Runtime class dictionary)
- cbor.TagMapper — DECLARES_METHOD → cbor.TagMapper.dumps (Runtime class dictionary)
- cbor.TagMapper — DECLARES_METHOD → cbor.TagMapper.encode (Runtime class dictionary)
- cbor.TagMapper — DECLARES_METHOD → cbor.TagMapper.load (Runtime class dictionary)
- cbor.TagMapper — DECLARES_METHOD → cbor.TagMapper.loads (Runtime class dictionary)
- cbor.TagMapper — INHERITS → __builtin__.object (Runtime class __bases__)
- cbor.Tag — INHERITS → __builtin__.object (Runtime class __bases__)
- cbor.UnknownTagException — INHERITS → exceptions.BaseException (Runtime class __bases__)
- cbor — IMPORTS → cbor.VERSION (Runtime module namespace reference)
- cbor — IMPORTS → cbor.cbor (Runtime module namespace reference)
- cbor — IMPORTS → cbor.tagmap (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:13Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 13 relationships.
