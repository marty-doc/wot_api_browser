# future.types.newdict runtime API

- Module: future.types.newdict
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:42Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### future.types.newdict

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseNewDict", 
    "_builtin_dict", 
    "newdict", 
    "newobject", 
    "sys", 
    "ver", 
    "with_metaclass"
  ]
}

### future.types.newdict.BaseNewDict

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

### future.types.newdict._builtin_dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

dict() -> new empty dictionary
dict(mapping) -> new dictionary initialized from a mapping object's
    (key, value) pairs
dict(iterable) -> new dictionary initialized as if via:
    d = {}
    for k, v in iterable:
        d[k] = v
dict(**kwargs) -> new dictionary initialized with the name=value pairs
    in the keyword argument list.  For example:  dict(one=1, two=2)

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "clear", 
    "copy", 
    "fromkeys", 
    "get", 
    "has_key", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values", 
    "viewitems", 
    "viewkeys", 
    "viewvalues"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.types.newdict.newdict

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

### future.types.newdict.newobject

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

### future.types.newdict.newobject.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newdict.newobject"
}

### future.types.newdict.with_metaclass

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

- future.types.newdict.BaseNewDict — INHERITS → __builtin__.type (Runtime class __bases__)
- future.types.newdict._builtin_dict — INHERITS → __builtin__.object (Runtime class __bases__)
- future.types.newdict.newdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- future.types.newdict.newobject — DECLARES_METHOD → future.types.newdict.newobject.next (Runtime class dictionary)
- future.types.newdict.newobject — INHERITS → __builtin__.object (Runtime class __bases__)
- future.types.newdict — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:42Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
