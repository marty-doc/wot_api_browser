# cbor.tagmap runtime API

- Module: cbor.tagmap
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:10Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### cbor.tagmap

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CBOR_TAG_CBOR", 
    "ClassTag", 
    "Tag", 
    "TagMapper", 
    "UnknownTagException", 
    "WrappedCBOR", 
    "_IS_PY3", 
    "dump", 
    "dumps", 
    "load", 
    "loads"
  ]
}

### cbor.tagmap.CBOR_TAG_CBOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### cbor.tagmap.ClassTag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### cbor.tagmap.Tag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### cbor.tagmap.TagMapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### cbor.tagmap.TagMapper.decode

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cbor.tagmap.TagMapper"
}

### cbor.tagmap.TagMapper.dump

- Kind: method
- Signature: (self, obj, fp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cbor.tagmap.TagMapper"
}

### cbor.tagmap.TagMapper.dumps

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cbor.tagmap.TagMapper"
}

### cbor.tagmap.TagMapper.encode

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cbor.tagmap.TagMapper"
}

### cbor.tagmap.TagMapper.load

- Kind: method
- Signature: (self, fp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cbor.tagmap.TagMapper"
}

### cbor.tagmap.TagMapper.loads

- Kind: method
- Signature: (self, blob)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cbor.tagmap.TagMapper"
}

### cbor.tagmap.UnknownTagException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.BaseException"
  ]
}

### cbor.tagmap.WrappedCBOR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "dump", 
    "dumps", 
    "wrap"
  ], 
  "bases": [
    "cbor.tagmap.ClassTag"
  ]
}

### cbor.tagmap.WrappedCBOR.dump

- Kind: method
- Signature: (ob, fp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cbor.tagmap.WrappedCBOR"
}

### cbor.tagmap.WrappedCBOR.dumps

- Kind: method
- Signature: (ob)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cbor.tagmap.WrappedCBOR"
}

### cbor.tagmap.WrappedCBOR.wrap

- Kind: method
- Signature: (ob)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cbor.tagmap.WrappedCBOR"
}

### cbor.tagmap._IS_PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cbor.tagmap.dump

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### cbor.tagmap.dumps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### cbor.tagmap.load

- Kind: function
- Signature: (fp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### cbor.tagmap.loads

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cbor.tagmap.ClassTag — INHERITS → __builtin__.object (Runtime class __bases__)
- cbor.tagmap.TagMapper — DECLARES_METHOD → cbor.tagmap.TagMapper.decode (Runtime class dictionary)
- cbor.tagmap.TagMapper — DECLARES_METHOD → cbor.tagmap.TagMapper.dump (Runtime class dictionary)
- cbor.tagmap.TagMapper — DECLARES_METHOD → cbor.tagmap.TagMapper.dumps (Runtime class dictionary)
- cbor.tagmap.TagMapper — DECLARES_METHOD → cbor.tagmap.TagMapper.encode (Runtime class dictionary)
- cbor.tagmap.TagMapper — DECLARES_METHOD → cbor.tagmap.TagMapper.load (Runtime class dictionary)
- cbor.tagmap.TagMapper — DECLARES_METHOD → cbor.tagmap.TagMapper.loads (Runtime class dictionary)
- cbor.tagmap.TagMapper — INHERITS → __builtin__.object (Runtime class __bases__)
- cbor.tagmap.Tag — INHERITS → __builtin__.object (Runtime class __bases__)
- cbor.tagmap.UnknownTagException — INHERITS → exceptions.BaseException (Runtime class __bases__)
- cbor.tagmap.WrappedCBOR — DECLARES_METHOD → cbor.tagmap.WrappedCBOR.dump (Runtime class dictionary)
- cbor.tagmap.WrappedCBOR — DECLARES_METHOD → cbor.tagmap.WrappedCBOR.dumps (Runtime class dictionary)
- cbor.tagmap.WrappedCBOR — DECLARES_METHOD → cbor.tagmap.WrappedCBOR.wrap (Runtime class dictionary)
- cbor.tagmap.WrappedCBOR — INHERITS → cbor.tagmap.ClassTag (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:23Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 14 relationships.
