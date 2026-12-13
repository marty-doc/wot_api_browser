# future.types.newstr runtime API

- Module: future.types.newstr
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:44Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### future.types.newstr

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BaseNewStr", 
    "Iterable", 
    "Number", 
    "PY3", 
    "isnewbytes", 
    "issubset", 
    "istext", 
    "newobject", 
    "newstr", 
    "no", 
    "with_metaclass"
  ]
}

### future.types.newstr.BaseNewStr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.type"
  ]
}

### future.types.newstr.Iterable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.types.newstr.Number

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.types.newstr.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### future.types.newstr.isnewbytes

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.types.newstr.issubset

- Kind: function
- Signature: (list1, list2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.types.newstr.istext

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.types.newstr.newobject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.types.newstr.newobject.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newobject"
}

### future.types.newstr.newstr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "decode", 
    "encode", 
    "endswith", 
    "find", 
    "format_map", 
    "index", 
    "isidentifier", 
    "isprintable", 
    "join", 
    "maketrans", 
    "no_convert_msg", 
    "partition", 
    "replace", 
    "rfind", 
    "rpartition", 
    "rsplit", 
    "split", 
    "splitlines", 
    "startswith", 
    "translate", 
    "unorderable_err"
  ], 
  "bases": [
    "__builtin__.unicode"
  ]
}

### future.types.newstr.newstr.decode

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr"
}

### future.types.newstr.newstr.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr"
}

### future.types.newstr.newstr.endswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr"
}

### future.types.newstr.newstr.find

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr"
}

### future.types.newstr.newstr.format_map

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr"
}

### future.types.newstr.newstr.index

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr"
}

### future.types.newstr.newstr.isidentifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr"
}

### future.types.newstr.newstr.isprintable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr"
}

### future.types.newstr.newstr.join

- Kind: method
- Signature: (self, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr"
}

### future.types.newstr.newstr.maketrans

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr"
}

### future.types.newstr.newstr.partition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr"
}

### future.types.newstr.newstr.replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr"
}

### future.types.newstr.newstr.rfind

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr"
}

### future.types.newstr.newstr.rpartition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr"
}

### future.types.newstr.newstr.rsplit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr"
}

### future.types.newstr.newstr.split

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr"
}

### future.types.newstr.newstr.splitlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr"
}

### future.types.newstr.newstr.startswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr"
}

### future.types.newstr.newstr.translate

- Kind: method
- Signature: (self, table)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr.newstr"
}

### future.types.newstr.no

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.types.newstr.with_metaclass

- Kind: function
- Signature: (meta, *bases)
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

- future.types.newstr.BaseNewStr — INHERITS → __builtin__.type (Runtime class __bases__)
- future.types.newstr.Iterable — INHERITS → __builtin__.object (Runtime class __bases__)
- future.types.newstr.Number — INHERITS → __builtin__.object (Runtime class __bases__)
- future.types.newstr.newobject — DECLARES_METHOD → future.types.newstr.newobject.next (Runtime class dictionary)
- future.types.newstr.newobject — INHERITS → __builtin__.object (Runtime class __bases__)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.decode (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.encode (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.endswith (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.find (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.format_map (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.index (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.isidentifier (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.isprintable (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.join (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.maketrans (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.partition (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.replace (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.rfind (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.rpartition (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.rsplit (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.split (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.splitlines (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.startswith (Runtime class dictionary)
- future.types.newstr.newstr — DECLARES_METHOD → future.types.newstr.newstr.translate (Runtime class dictionary)
- future.types.newstr.newstr — INHERITS → __builtin__.unicode (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:44Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 25 relationships.
