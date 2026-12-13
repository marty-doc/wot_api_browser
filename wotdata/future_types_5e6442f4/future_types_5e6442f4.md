# future.types runtime API

- Module: future.types
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:20Z
- Symbols: 65
- Resources: 0

## Runtime symbols

### future.types

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "Integral", 
    "absolute_import", 
    "disallow_types", 
    "division", 
    "functools", 
    "issubset", 
    "newbytes", 
    "newdict", 
    "newint", 
    "newlist", 
    "newobject", 
    "newrange", 
    "newstr", 
    "newtypes", 
    "no", 
    "print_function", 
    "utils"
  ]
}

### future.types.Integral

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "denominator", 
    "numerator"
  ], 
  "bases": [
    "numbers.Rational"
  ]
}

### future.types.Integral.denominator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.types.Integral"
}

### future.types.Integral.numerator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.types.Integral"
}

### future.types.disallow_types

- Kind: function
- Signature: (argnums, disallowed_types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.types.issubset

- Kind: function
- Signature: (list1, list2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.types.newbytes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "decode", 
    "encode", 
    "endswith", 
    "find", 
    "fromhex", 
    "index", 
    "join", 
    "lower", 
    "maketrans", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "unorderable_err", 
    "upper"
  ], 
  "bases": [
    "__builtin__.str"
  ]
}

### future.types.newbytes.decode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes"
}

### future.types.newbytes.encode

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes"
}

### future.types.newbytes.endswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes"
}

### future.types.newbytes.find

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes"
}

### future.types.newbytes.fromhex

- Kind: method
- Signature: (cls, string)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes"
}

### future.types.newbytes.index

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes"
}

### future.types.newbytes.join

- Kind: method
- Signature: (self, iterable_of_bytes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes"
}

### future.types.newbytes.lower

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes"
}

### future.types.newbytes.maketrans

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes"
}

### future.types.newbytes.partition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes"
}

### future.types.newbytes.replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes"
}

### future.types.newbytes.rfind

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes"
}

### future.types.newbytes.rindex

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes"
}

### future.types.newbytes.rpartition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes"
}

### future.types.newbytes.rsplit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes"
}

### future.types.newbytes.rstrip

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes"
}

### future.types.newbytes.split

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes"
}

### future.types.newbytes.splitlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes"
}

### future.types.newbytes.startswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes"
}

### future.types.newbytes.strip

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes"
}

### future.types.newbytes.upper

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newbytes"
}

### future.types.newdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "items", 
    "keys", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### future.types.newint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "from_bytes", 
    "to_bytes"
  ], 
  "bases": [
    "__builtin__.long"
  ]
}

### future.types.newint.from_bytes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newint"
}

### future.types.newint.to_bytes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newint"
}

### future.types.newlist

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "clear", 
    "copy"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### future.types.newlist.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newlist"
}

### future.types.newlist.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newlist"
}

### future.types.newobject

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

### future.types.newobject.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newobject"
}

### future.types.newrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### future.types.newrange._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newrange"
}

### future.types.newrange.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newrange"
}

### future.types.newrange.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newrange"
}

### future.types.newrange.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.types.newrange"
}

### future.types.newrange.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.types.newrange"
}

### future.types.newrange.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.types.newrange"
}

### future.types.newstr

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

### future.types.newstr.decode

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr"
}

### future.types.newstr.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr"
}

### future.types.newstr.endswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr"
}

### future.types.newstr.find

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr"
}

### future.types.newstr.format_map

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr"
}

### future.types.newstr.index

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr"
}

### future.types.newstr.isidentifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr"
}

### future.types.newstr.isprintable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr"
}

### future.types.newstr.join

- Kind: method
- Signature: (self, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr"
}

### future.types.newstr.maketrans

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr"
}

### future.types.newstr.partition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr"
}

### future.types.newstr.replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr"
}

### future.types.newstr.rfind

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr"
}

### future.types.newstr.rpartition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr"
}

### future.types.newstr.rsplit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr"
}

### future.types.newstr.split

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr"
}

### future.types.newstr.splitlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr"
}

### future.types.newstr.startswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr"
}

### future.types.newstr.translate

- Kind: method
- Signature: (self, table)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newstr"
}

### future.types.no

- Kind: function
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

- future.types.Integral — DECLARES_PROPERTY → future.types.Integral.denominator (Runtime property descriptor)
- future.types.Integral — DECLARES_PROPERTY → future.types.Integral.numerator (Runtime property descriptor)
- future.types.Integral — INHERITS → numbers.Rational (Runtime class __bases__)
- future.types.newbytes — DECLARES_METHOD → future.types.newbytes.decode (Runtime class dictionary)
- future.types.newbytes — DECLARES_METHOD → future.types.newbytes.encode (Runtime class dictionary)
- future.types.newbytes — DECLARES_METHOD → future.types.newbytes.endswith (Runtime class dictionary)
- future.types.newbytes — DECLARES_METHOD → future.types.newbytes.find (Runtime class dictionary)
- future.types.newbytes — DECLARES_METHOD → future.types.newbytes.fromhex (Runtime class dictionary)
- future.types.newbytes — DECLARES_METHOD → future.types.newbytes.index (Runtime class dictionary)
- future.types.newbytes — DECLARES_METHOD → future.types.newbytes.join (Runtime class dictionary)
- future.types.newbytes — DECLARES_METHOD → future.types.newbytes.lower (Runtime class dictionary)
- future.types.newbytes — DECLARES_METHOD → future.types.newbytes.maketrans (Runtime class dictionary)
- future.types.newbytes — DECLARES_METHOD → future.types.newbytes.partition (Runtime class dictionary)
- future.types.newbytes — DECLARES_METHOD → future.types.newbytes.replace (Runtime class dictionary)
- future.types.newbytes — DECLARES_METHOD → future.types.newbytes.rfind (Runtime class dictionary)
- future.types.newbytes — DECLARES_METHOD → future.types.newbytes.rindex (Runtime class dictionary)
- future.types.newbytes — DECLARES_METHOD → future.types.newbytes.rpartition (Runtime class dictionary)
- future.types.newbytes — DECLARES_METHOD → future.types.newbytes.rsplit (Runtime class dictionary)
- future.types.newbytes — DECLARES_METHOD → future.types.newbytes.rstrip (Runtime class dictionary)
- future.types.newbytes — DECLARES_METHOD → future.types.newbytes.split (Runtime class dictionary)
- future.types.newbytes — DECLARES_METHOD → future.types.newbytes.splitlines (Runtime class dictionary)
- future.types.newbytes — DECLARES_METHOD → future.types.newbytes.startswith (Runtime class dictionary)
- future.types.newbytes — DECLARES_METHOD → future.types.newbytes.strip (Runtime class dictionary)
- future.types.newbytes — DECLARES_METHOD → future.types.newbytes.upper (Runtime class dictionary)
- future.types.newbytes — INHERITS → __builtin__.str (Runtime class __bases__)
- future.types.newdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- future.types.newint — DECLARES_METHOD → future.types.newint.from_bytes (Runtime class dictionary)
- future.types.newint — DECLARES_METHOD → future.types.newint.to_bytes (Runtime class dictionary)
- future.types.newint — INHERITS → __builtin__.long (Runtime class __bases__)
- future.types.newlist — DECLARES_METHOD → future.types.newlist.clear (Runtime class dictionary)
- future.types.newlist — DECLARES_METHOD → future.types.newlist.copy (Runtime class dictionary)
- future.types.newlist — INHERITS → __builtin__.list (Runtime class __bases__)
- future.types.newobject — DECLARES_METHOD → future.types.newobject.next (Runtime class dictionary)
- future.types.newobject — INHERITS → __builtin__.object (Runtime class __bases__)
- future.types.newrange — DECLARES_METHOD → future.types.newrange._newrange__getitem_slice (Runtime class dictionary)
- future.types.newrange — DECLARES_METHOD → future.types.newrange.count (Runtime class dictionary)
- future.types.newrange — DECLARES_METHOD → future.types.newrange.index (Runtime class dictionary)
- future.types.newrange — DECLARES_PROPERTY → future.types.newrange.start (Runtime property descriptor)
- future.types.newrange — DECLARES_PROPERTY → future.types.newrange.step (Runtime property descriptor)
- future.types.newrange — DECLARES_PROPERTY → future.types.newrange.stop (Runtime property descriptor)
- future.types.newrange — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- future.types.newstr — DECLARES_METHOD → future.types.newstr.decode (Runtime class dictionary)
- future.types.newstr — DECLARES_METHOD → future.types.newstr.encode (Runtime class dictionary)
- future.types.newstr — DECLARES_METHOD → future.types.newstr.endswith (Runtime class dictionary)
- future.types.newstr — DECLARES_METHOD → future.types.newstr.find (Runtime class dictionary)
- future.types.newstr — DECLARES_METHOD → future.types.newstr.format_map (Runtime class dictionary)
- future.types.newstr — DECLARES_METHOD → future.types.newstr.index (Runtime class dictionary)
- future.types.newstr — DECLARES_METHOD → future.types.newstr.isidentifier (Runtime class dictionary)
- future.types.newstr — DECLARES_METHOD → future.types.newstr.isprintable (Runtime class dictionary)
- future.types.newstr — DECLARES_METHOD → future.types.newstr.join (Runtime class dictionary)
- future.types.newstr — DECLARES_METHOD → future.types.newstr.maketrans (Runtime class dictionary)
- future.types.newstr — DECLARES_METHOD → future.types.newstr.partition (Runtime class dictionary)
- future.types.newstr — DECLARES_METHOD → future.types.newstr.replace (Runtime class dictionary)
- future.types.newstr — DECLARES_METHOD → future.types.newstr.rfind (Runtime class dictionary)
- future.types.newstr — DECLARES_METHOD → future.types.newstr.rpartition (Runtime class dictionary)
- future.types.newstr — DECLARES_METHOD → future.types.newstr.rsplit (Runtime class dictionary)
- future.types.newstr — DECLARES_METHOD → future.types.newstr.split (Runtime class dictionary)
- future.types.newstr — DECLARES_METHOD → future.types.newstr.splitlines (Runtime class dictionary)
- future.types.newstr — DECLARES_METHOD → future.types.newstr.startswith (Runtime class dictionary)
- future.types.newstr — DECLARES_METHOD → future.types.newstr.translate (Runtime class dictionary)
- future.types.newstr — INHERITS → __builtin__.unicode (Runtime class __bases__)
- future.types — IMPORTS → functools (Runtime module namespace reference)
- future.types — IMPORTS → future.utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:42Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 63 relationships.
