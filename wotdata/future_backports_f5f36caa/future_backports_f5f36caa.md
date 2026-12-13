# future.backports runtime API

- Module: future.backports
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:18Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### future.backports

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ChainMap", 
    "Counter", 
    "OrderedDict", 
    "_count_elements", 
    "absolute_import", 
    "ceil", 
    "check_output", 
    "cmp_to_key", 
    "count", 
    "import_top_level_modules", 
    "misc", 
    "recursive_repr", 
    "sys"
  ]
}

### future.backports.ChainMap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "get", 
    "new_child", 
    "parents", 
    "pop", 
    "popitem"
  ], 
  "bases": [
    "_abcoll.MutableMapping"
  ]
}

### future.backports.ChainMap.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.ChainMap"
}

### future.backports.ChainMap.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.ChainMap"
}

### future.backports.ChainMap.fromkeys

- Kind: method
- Signature: (cls, iterable, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.ChainMap"
}

### future.backports.ChainMap.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.ChainMap"
}

### future.backports.ChainMap.new_child

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.ChainMap"
}

### future.backports.ChainMap.parents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.backports.ChainMap"
}

### future.backports.ChainMap.pop

- Kind: method
- Signature: (self, key, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.ChainMap"
}

### future.backports.ChainMap.popitem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.ChainMap"
}

### future.backports.Counter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "copy", 
    "elements", 
    "fromkeys", 
    "most_common", 
    "subtract", 
    "update"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### future.backports.Counter.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.Counter"
}

### future.backports.Counter.elements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.Counter"
}

### future.backports.Counter.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.Counter"
}

### future.backports.Counter.most_common

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.Counter"
}

### future.backports.Counter.subtract

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.Counter"
}

### future.backports.Counter.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.Counter"
}

### future.backports.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_OrderedDict__marker", 
    "_OrderedDict__update", 
    "clear", 
    "copy", 
    "fromkeys", 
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
    "__builtin__.dict"
  ]
}

### future.backports.OrderedDict._OrderedDict__update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.OrderedDict"
}

### future.backports.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.OrderedDict"
}

### future.backports.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.OrderedDict"
}

### future.backports.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.OrderedDict"
}

### future.backports.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.OrderedDict"
}

### future.backports.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.OrderedDict"
}

### future.backports.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.OrderedDict"
}

### future.backports.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.OrderedDict"
}

### future.backports.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.OrderedDict"
}

### future.backports.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.OrderedDict"
}

### future.backports.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.OrderedDict"
}

### future.backports.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.OrderedDict"
}

### future.backports.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.OrderedDict"
}

### future.backports.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.OrderedDict"
}

### future.backports.OrderedDict.viewitems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.OrderedDict"
}

### future.backports.OrderedDict.viewkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.OrderedDict"
}

### future.backports.OrderedDict.viewvalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.backports.OrderedDict"
}

### future.backports._count_elements

- Kind: function
- Signature: (mapping, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.backports.ceil

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.backports.check_output

- Kind: function
- Signature: (*popenargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.backports.cmp_to_key

- Kind: function
- Signature: (mycmp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.backports.count

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

count(start=0, step=1) --> count object

Return a count object whose .next() method returns consecutive values.
Equivalent to:

    def count(firstval=0, step=1):
        x = firstval
        while 1:
            yield x
            x += step


Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.backports.import_top_level_modules

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.backports.recursive_repr

- Kind: function
- Signature: (fillvalue=...)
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

- future.backports.ChainMap — DECLARES_METHOD → future.backports.ChainMap.clear (Runtime class dictionary)
- future.backports.ChainMap — DECLARES_METHOD → future.backports.ChainMap.copy (Runtime class dictionary)
- future.backports.ChainMap — DECLARES_METHOD → future.backports.ChainMap.fromkeys (Runtime class dictionary)
- future.backports.ChainMap — DECLARES_METHOD → future.backports.ChainMap.get (Runtime class dictionary)
- future.backports.ChainMap — DECLARES_METHOD → future.backports.ChainMap.new_child (Runtime class dictionary)
- future.backports.ChainMap — DECLARES_METHOD → future.backports.ChainMap.pop (Runtime class dictionary)
- future.backports.ChainMap — DECLARES_METHOD → future.backports.ChainMap.popitem (Runtime class dictionary)
- future.backports.ChainMap — DECLARES_PROPERTY → future.backports.ChainMap.parents (Runtime property descriptor)
- future.backports.ChainMap — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- future.backports.Counter — DECLARES_METHOD → future.backports.Counter.copy (Runtime class dictionary)
- future.backports.Counter — DECLARES_METHOD → future.backports.Counter.elements (Runtime class dictionary)
- future.backports.Counter — DECLARES_METHOD → future.backports.Counter.fromkeys (Runtime class dictionary)
- future.backports.Counter — DECLARES_METHOD → future.backports.Counter.most_common (Runtime class dictionary)
- future.backports.Counter — DECLARES_METHOD → future.backports.Counter.subtract (Runtime class dictionary)
- future.backports.Counter — DECLARES_METHOD → future.backports.Counter.update (Runtime class dictionary)
- future.backports.Counter — INHERITS → __builtin__.dict (Runtime class __bases__)
- future.backports.OrderedDict — DECLARES_METHOD → future.backports.OrderedDict._OrderedDict__update (Runtime class dictionary)
- future.backports.OrderedDict — DECLARES_METHOD → future.backports.OrderedDict.clear (Runtime class dictionary)
- future.backports.OrderedDict — DECLARES_METHOD → future.backports.OrderedDict.copy (Runtime class dictionary)
- future.backports.OrderedDict — DECLARES_METHOD → future.backports.OrderedDict.fromkeys (Runtime class dictionary)
- future.backports.OrderedDict — DECLARES_METHOD → future.backports.OrderedDict.items (Runtime class dictionary)
- future.backports.OrderedDict — DECLARES_METHOD → future.backports.OrderedDict.iteritems (Runtime class dictionary)
- future.backports.OrderedDict — DECLARES_METHOD → future.backports.OrderedDict.iterkeys (Runtime class dictionary)
- future.backports.OrderedDict — DECLARES_METHOD → future.backports.OrderedDict.itervalues (Runtime class dictionary)
- future.backports.OrderedDict — DECLARES_METHOD → future.backports.OrderedDict.keys (Runtime class dictionary)
- future.backports.OrderedDict — DECLARES_METHOD → future.backports.OrderedDict.pop (Runtime class dictionary)
- future.backports.OrderedDict — DECLARES_METHOD → future.backports.OrderedDict.popitem (Runtime class dictionary)
- future.backports.OrderedDict — DECLARES_METHOD → future.backports.OrderedDict.setdefault (Runtime class dictionary)
- future.backports.OrderedDict — DECLARES_METHOD → future.backports.OrderedDict.update (Runtime class dictionary)
- future.backports.OrderedDict — DECLARES_METHOD → future.backports.OrderedDict.values (Runtime class dictionary)
- future.backports.OrderedDict — DECLARES_METHOD → future.backports.OrderedDict.viewitems (Runtime class dictionary)
- future.backports.OrderedDict — DECLARES_METHOD → future.backports.OrderedDict.viewkeys (Runtime class dictionary)
- future.backports.OrderedDict — DECLARES_METHOD → future.backports.OrderedDict.viewvalues (Runtime class dictionary)
- future.backports.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- future.backports.count — INHERITS → __builtin__.object (Runtime class __bases__)
- future.backports — IMPORTS → future.backports.misc (Runtime module namespace reference)
- future.backports — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:35Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 37 relationships.
