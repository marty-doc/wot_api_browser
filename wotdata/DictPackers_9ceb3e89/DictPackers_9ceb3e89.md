# DictPackers runtime API

- Module: DictPackers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:11Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### DictPackers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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
  "attribute_count": 7, 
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
  "owner_class": "DictPackers.DeltaPacker"
}

### DictPackers.DeltaPacker.unpack

- Kind: method
- Signature: (self, seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.DeltaPacker"
}

### DictPackers.DictPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "owner_class": "DictPackers.DictPacker"
}

### DictPackers.DictPacker.getChecksum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.DictPacker"
}

### DictPackers.DictPacker.getDefaultValue

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.DictPacker"
}

### DictPackers.DictPacker.pack

- Kind: method
- Signature: (self, dataDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.DictPacker"
}

### DictPackers.DictPacker.unpack

- Kind: method
- Signature: (self, dataList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.DictPacker"
}

### DictPackers.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DictPackers.MergeDictPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "DictPackers.MergeDictPacker"
}

### DictPackers.MergeDictPacker.meta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.MergeDictPacker"
}

### DictPackers.MergeDictPacker.pack

- Kind: method
- Signature: (self, dataDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.MergeDictPacker"
}

### DictPackers.MergeDictPacker.unpack

- Kind: method
- Signature: (self, dataList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.MergeDictPacker"
}

### DictPackers.Meta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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
  "owner_class": "DictPackers.Meta"
}

### DictPackers.Meta.defaults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.Meta"
}

### DictPackers.Meta.getDataByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.Meta"
}

### DictPackers.Meta.getDefaultValue

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.Meta"
}

### DictPackers.Meta.getDefaultValueByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.Meta"
}

### DictPackers.Meta.indexOf

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.Meta"
}

### DictPackers.Meta.meta

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.Meta"
}

### DictPackers.Meta.nameOf

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.Meta"
}

### DictPackers.Meta.names

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.Meta"
}

### DictPackers.SimpleDictPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "DictPackers.SimpleDictPacker"
}

### DictPackers.SimpleDictPacker.unpack

- Kind: method
- Signature: (self, dataList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.SimpleDictPacker"
}

### DictPackers.ValueReplayPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "DictPackers.ValueReplayPacker"
}

### DictPackers.ValueReplayPacker.unpack

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DictPackers.ValueReplayPacker"
}

### DictPackers.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 2, 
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
  "callable": true
}

### DictPackers.getMutability

- Kind: function
- Signature: (transportType, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DictPackers.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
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
  "callable": true
}

### DictPackers.round_py2_style_int

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DictPackers.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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
  "attribute_count": 9, 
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

- 2026-12-12T22:40:11Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 33 relationships.
