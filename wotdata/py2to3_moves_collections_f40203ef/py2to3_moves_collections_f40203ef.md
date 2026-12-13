# py2to3.moves.collections runtime API

- Module: py2to3.moves.collections
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:28Z
- Symbols: 155
- Resources: 0

## Runtime symbols

### py2to3.moves.collections

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "Callable", 
    "ChainMap", 
    "Container", 
    "Counter", 
    "Hashable", 
    "ItemsView", 
    "Iterable", 
    "Iterator", 
    "KeysView", 
    "Mapping", 
    "MappingView", 
    "MutableMapping", 
    "MutableSequence", 
    "MutableSet", 
    "OrderedDict", 
    "PY3", 
    "Sequence", 
    "Set", 
    "Sized", 
    "UserDict", 
    "UserList", 
    "UserString", 
    "ValuesView", 
    "abc", 
    "absolute_import", 
    "count", 
    "defaultdict", 
    "deque", 
    "namedtuple", 
    "recursive_repr"
  ]
}

### py2to3.moves.collections.Callable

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

### py2to3.moves.collections.ChainMap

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

### py2to3.moves.collections.ChainMap.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.ChainMap"
}

### py2to3.moves.collections.ChainMap.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.ChainMap"
}

### py2to3.moves.collections.ChainMap.fromkeys

- Kind: method
- Signature: (cls, iterable, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.ChainMap"
}

### py2to3.moves.collections.ChainMap.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.ChainMap"
}

### py2to3.moves.collections.ChainMap.new_child

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.ChainMap"
}

### py2to3.moves.collections.ChainMap.parents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "py2to3.moves.collections.ChainMap"
}

### py2to3.moves.collections.ChainMap.pop

- Kind: method
- Signature: (self, key, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.ChainMap"
}

### py2to3.moves.collections.ChainMap.popitem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.ChainMap"
}

### py2to3.moves.collections.Container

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

### py2to3.moves.collections.Counter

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

### py2to3.moves.collections.Counter.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.Counter"
}

### py2to3.moves.collections.Counter.elements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.Counter"
}

### py2to3.moves.collections.Counter.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.Counter"
}

### py2to3.moves.collections.Counter.most_common

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.Counter"
}

### py2to3.moves.collections.Counter.subtract

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.Counter"
}

### py2to3.moves.collections.Counter.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.Counter"
}

### py2to3.moves.collections.Hashable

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

### py2to3.moves.collections.ItemsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_from_iterable"
  ], 
  "bases": [
    "_abcoll.MappingView", 
    "_abcoll.Set"
  ]
}

### py2to3.moves.collections.ItemsView._from_iterable

- Kind: method
- Signature: (self, it)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.ItemsView"
}

### py2to3.moves.collections.Iterable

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

### py2to3.moves.collections.Iterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "next"
  ], 
  "bases": [
    "_abcoll.Iterable"
  ]
}

### py2to3.moves.collections.Iterator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.Iterator"
}

### py2to3.moves.collections.KeysView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_from_iterable"
  ], 
  "bases": [
    "_abcoll.MappingView", 
    "_abcoll.Set"
  ]
}

### py2to3.moves.collections.KeysView._from_iterable

- Kind: method
- Signature: (self, it)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.KeysView"
}

### py2to3.moves.collections.Mapping

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "values"
  ], 
  "bases": [
    "_abcoll.Sized", 
    "_abcoll.Iterable", 
    "_abcoll.Container"
  ]
}

### py2to3.moves.collections.Mapping.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.Mapping"
}

### py2to3.moves.collections.Mapping.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.Mapping"
}

### py2to3.moves.collections.Mapping.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.Mapping"
}

### py2to3.moves.collections.Mapping.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.Mapping"
}

### py2to3.moves.collections.Mapping.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.Mapping"
}

### py2to3.moves.collections.Mapping.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.Mapping"
}

### py2to3.moves.collections.Mapping.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.Mapping"
}

### py2to3.moves.collections.MappingView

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
    "_abcoll.Sized"
  ]
}

### py2to3.moves.collections.MutableMapping

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_MutableMapping__marker", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update"
  ], 
  "bases": [
    "_abcoll.Mapping"
  ]
}

### py2to3.moves.collections.MutableMapping.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.MutableMapping"
}

### py2to3.moves.collections.MutableMapping.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.MutableMapping"
}

### py2to3.moves.collections.MutableMapping.popitem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.MutableMapping"
}

### py2to3.moves.collections.MutableMapping.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.MutableMapping"
}

### py2to3.moves.collections.MutableMapping.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.MutableMapping"
}

### py2to3.moves.collections.MutableSequence

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "append", 
    "extend", 
    "insert", 
    "pop", 
    "remove", 
    "reverse"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### py2to3.moves.collections.MutableSequence.append

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.MutableSequence"
}

### py2to3.moves.collections.MutableSequence.extend

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.MutableSequence"
}

### py2to3.moves.collections.MutableSequence.insert

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.MutableSequence"
}

### py2to3.moves.collections.MutableSequence.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.MutableSequence"
}

### py2to3.moves.collections.MutableSequence.remove

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.MutableSequence"
}

### py2to3.moves.collections.MutableSequence.reverse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.MutableSequence"
}

### py2to3.moves.collections.MutableSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "add", 
    "clear", 
    "discard", 
    "pop", 
    "remove"
  ], 
  "bases": [
    "_abcoll.Set"
  ]
}

### py2to3.moves.collections.MutableSet.add

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.MutableSet"
}

### py2to3.moves.collections.MutableSet.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.MutableSet"
}

### py2to3.moves.collections.MutableSet.discard

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.MutableSet"
}

### py2to3.moves.collections.MutableSet.pop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.MutableSet"
}

### py2to3.moves.collections.MutableSet.remove

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.MutableSet"
}

### py2to3.moves.collections.OrderedDict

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

### py2to3.moves.collections.OrderedDict._OrderedDict__update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.OrderedDict"
}

### py2to3.moves.collections.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.OrderedDict"
}

### py2to3.moves.collections.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.OrderedDict"
}

### py2to3.moves.collections.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.OrderedDict"
}

### py2to3.moves.collections.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.OrderedDict"
}

### py2to3.moves.collections.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.OrderedDict"
}

### py2to3.moves.collections.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.OrderedDict"
}

### py2to3.moves.collections.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.OrderedDict"
}

### py2to3.moves.collections.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.OrderedDict"
}

### py2to3.moves.collections.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.OrderedDict"
}

### py2to3.moves.collections.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.OrderedDict"
}

### py2to3.moves.collections.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.OrderedDict"
}

### py2to3.moves.collections.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.OrderedDict"
}

### py2to3.moves.collections.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.OrderedDict"
}

### py2to3.moves.collections.OrderedDict.viewitems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.OrderedDict"
}

### py2to3.moves.collections.OrderedDict.viewkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.OrderedDict"
}

### py2to3.moves.collections.OrderedDict.viewvalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.OrderedDict"
}

### py2to3.moves.collections.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### py2to3.moves.collections.Sequence

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "count", 
    "index"
  ], 
  "bases": [
    "_abcoll.Sized", 
    "_abcoll.Iterable", 
    "_abcoll.Container"
  ]
}

### py2to3.moves.collections.Sequence.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.Sequence"
}

### py2to3.moves.collections.Sequence.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.Sequence"
}

### py2to3.moves.collections.Set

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
    "_from_iterable", 
    "_hash", 
    "isdisjoint"
  ], 
  "bases": [
    "_abcoll.Sized", 
    "_abcoll.Iterable", 
    "_abcoll.Container"
  ]
}

### py2to3.moves.collections.Set._from_iterable

- Kind: method
- Signature: (cls, it)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.Set"
}

### py2to3.moves.collections.Set._hash

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.Set"
}

### py2to3.moves.collections.Set.isdisjoint

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.Set"
}

### py2to3.moves.collections.Sized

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

### py2to3.moves.collections.UserDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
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
    "values"
  ], 
  "bases": []
}

### py2to3.moves.collections.UserDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserDict"
}

### py2to3.moves.collections.UserDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserDict"
}

### py2to3.moves.collections.UserDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserDict"
}

### py2to3.moves.collections.UserDict.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserDict"
}

### py2to3.moves.collections.UserDict.has_key

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserDict"
}

### py2to3.moves.collections.UserDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserDict"
}

### py2to3.moves.collections.UserDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserDict"
}

### py2to3.moves.collections.UserDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserDict"
}

### py2to3.moves.collections.UserDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserDict"
}

### py2to3.moves.collections.UserDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserDict"
}

### py2to3.moves.collections.UserDict.pop

- Kind: method
- Signature: (self, key, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserDict"
}

### py2to3.moves.collections.UserDict.popitem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserDict"
}

### py2to3.moves.collections.UserDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserDict"
}

### py2to3.moves.collections.UserDict.update

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserDict"
}

### py2to3.moves.collections.UserDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserDict"
}

### py2to3.moves.collections.UserList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "_UserList__cast", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "append", 
    "count", 
    "extend", 
    "index", 
    "insert", 
    "pop", 
    "remove", 
    "reverse", 
    "sort"
  ], 
  "bases": [
    "_abcoll.MutableSequence"
  ]
}

### py2to3.moves.collections.UserList._UserList__cast

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserList"
}

### py2to3.moves.collections.UserList.append

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserList"
}

### py2to3.moves.collections.UserList.count

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserList"
}

### py2to3.moves.collections.UserList.extend

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserList"
}

### py2to3.moves.collections.UserList.index

- Kind: method
- Signature: (self, item, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserList"
}

### py2to3.moves.collections.UserList.insert

- Kind: method
- Signature: (self, i, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserList"
}

### py2to3.moves.collections.UserList.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserList"
}

### py2to3.moves.collections.UserList.remove

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserList"
}

### py2to3.moves.collections.UserList.reverse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserList"
}

### py2to3.moves.collections.UserList.sort

- Kind: method
- Signature: (self, *args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserList"
}

### py2to3.moves.collections.UserString

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 64, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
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
    "_abcoll.Sequence"
  ]
}

### py2to3.moves.collections.UserString.capitalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.center

- Kind: method
- Signature: (self, width, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.count

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.decode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.endswith

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.expandtabs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.find

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.index

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.isalnum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.isalpha

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.isdecimal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.isdigit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.islower

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.isnumeric

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.isspace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.istitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.isupper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.join

- Kind: method
- Signature: (self, seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.ljust

- Kind: method
- Signature: (self, width, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.lower

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.lstrip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.partition

- Kind: method
- Signature: (self, sep)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.replace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.rfind

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.rindex

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.rjust

- Kind: method
- Signature: (self, width, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.rpartition

- Kind: method
- Signature: (self, sep)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.rsplit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.rstrip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.split

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.splitlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.startswith

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.strip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.swapcase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.title

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.translate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.upper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.UserString.zfill

- Kind: method
- Signature: (self, width)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.UserString"
}

### py2to3.moves.collections.ValuesView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "_abcoll.MappingView"
  ]
}

### py2to3.moves.collections.count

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

### py2to3.moves.collections.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### py2to3.moves.collections.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### py2to3.moves.collections.namedtuple

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.collections.recursive_repr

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

- py2to3.moves.collections.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- py2to3.moves.collections.ChainMap — DECLARES_METHOD → py2to3.moves.collections.ChainMap.clear (Runtime class dictionary)
- py2to3.moves.collections.ChainMap — DECLARES_METHOD → py2to3.moves.collections.ChainMap.copy (Runtime class dictionary)
- py2to3.moves.collections.ChainMap — DECLARES_METHOD → py2to3.moves.collections.ChainMap.fromkeys (Runtime class dictionary)
- py2to3.moves.collections.ChainMap — DECLARES_METHOD → py2to3.moves.collections.ChainMap.get (Runtime class dictionary)
- py2to3.moves.collections.ChainMap — DECLARES_METHOD → py2to3.moves.collections.ChainMap.new_child (Runtime class dictionary)
- py2to3.moves.collections.ChainMap — DECLARES_METHOD → py2to3.moves.collections.ChainMap.pop (Runtime class dictionary)
- py2to3.moves.collections.ChainMap — DECLARES_METHOD → py2to3.moves.collections.ChainMap.popitem (Runtime class dictionary)
- py2to3.moves.collections.ChainMap — DECLARES_PROPERTY → py2to3.moves.collections.ChainMap.parents (Runtime property descriptor)
- py2to3.moves.collections.ChainMap — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- py2to3.moves.collections.Container — INHERITS → __builtin__.object (Runtime class __bases__)
- py2to3.moves.collections.Counter — DECLARES_METHOD → py2to3.moves.collections.Counter.copy (Runtime class dictionary)
- py2to3.moves.collections.Counter — DECLARES_METHOD → py2to3.moves.collections.Counter.elements (Runtime class dictionary)
- py2to3.moves.collections.Counter — DECLARES_METHOD → py2to3.moves.collections.Counter.fromkeys (Runtime class dictionary)
- py2to3.moves.collections.Counter — DECLARES_METHOD → py2to3.moves.collections.Counter.most_common (Runtime class dictionary)
- py2to3.moves.collections.Counter — DECLARES_METHOD → py2to3.moves.collections.Counter.subtract (Runtime class dictionary)
- py2to3.moves.collections.Counter — DECLARES_METHOD → py2to3.moves.collections.Counter.update (Runtime class dictionary)
- py2to3.moves.collections.Counter — INHERITS → __builtin__.dict (Runtime class __bases__)
- py2to3.moves.collections.Hashable — INHERITS → __builtin__.object (Runtime class __bases__)
- py2to3.moves.collections.ItemsView — DECLARES_METHOD → py2to3.moves.collections.ItemsView._from_iterable (Runtime class dictionary)
- py2to3.moves.collections.ItemsView — INHERITS → _abcoll.MappingView (Runtime class __bases__)
- py2to3.moves.collections.ItemsView — INHERITS → _abcoll.Set (Runtime class __bases__)
- py2to3.moves.collections.Iterable — INHERITS → __builtin__.object (Runtime class __bases__)
- py2to3.moves.collections.Iterator — DECLARES_METHOD → py2to3.moves.collections.Iterator.next (Runtime class dictionary)
- py2to3.moves.collections.Iterator — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- py2to3.moves.collections.KeysView — DECLARES_METHOD → py2to3.moves.collections.KeysView._from_iterable (Runtime class dictionary)
- py2to3.moves.collections.KeysView — INHERITS → _abcoll.MappingView (Runtime class __bases__)
- py2to3.moves.collections.KeysView — INHERITS → _abcoll.Set (Runtime class __bases__)
- py2to3.moves.collections.MappingView — INHERITS → _abcoll.Sized (Runtime class __bases__)
- py2to3.moves.collections.Mapping — DECLARES_METHOD → py2to3.moves.collections.Mapping.get (Runtime class dictionary)
- py2to3.moves.collections.Mapping — DECLARES_METHOD → py2to3.moves.collections.Mapping.items (Runtime class dictionary)
- py2to3.moves.collections.Mapping — DECLARES_METHOD → py2to3.moves.collections.Mapping.iteritems (Runtime class dictionary)
- py2to3.moves.collections.Mapping — DECLARES_METHOD → py2to3.moves.collections.Mapping.iterkeys (Runtime class dictionary)
- py2to3.moves.collections.Mapping — DECLARES_METHOD → py2to3.moves.collections.Mapping.itervalues (Runtime class dictionary)
- py2to3.moves.collections.Mapping — DECLARES_METHOD → py2to3.moves.collections.Mapping.keys (Runtime class dictionary)
- py2to3.moves.collections.Mapping — DECLARES_METHOD → py2to3.moves.collections.Mapping.values (Runtime class dictionary)
- py2to3.moves.collections.Mapping — INHERITS → _abcoll.Container (Runtime class __bases__)
- py2to3.moves.collections.Mapping — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- py2to3.moves.collections.Mapping — INHERITS → _abcoll.Sized (Runtime class __bases__)
- py2to3.moves.collections.MutableMapping — DECLARES_METHOD → py2to3.moves.collections.MutableMapping.clear (Runtime class dictionary)
- py2to3.moves.collections.MutableMapping — DECLARES_METHOD → py2to3.moves.collections.MutableMapping.pop (Runtime class dictionary)
- py2to3.moves.collections.MutableMapping — DECLARES_METHOD → py2to3.moves.collections.MutableMapping.popitem (Runtime class dictionary)
- py2to3.moves.collections.MutableMapping — DECLARES_METHOD → py2to3.moves.collections.MutableMapping.setdefault (Runtime class dictionary)
- py2to3.moves.collections.MutableMapping — DECLARES_METHOD → py2to3.moves.collections.MutableMapping.update (Runtime class dictionary)
- py2to3.moves.collections.MutableMapping — INHERITS → _abcoll.Mapping (Runtime class __bases__)
- py2to3.moves.collections.MutableSequence — DECLARES_METHOD → py2to3.moves.collections.MutableSequence.append (Runtime class dictionary)
- py2to3.moves.collections.MutableSequence — DECLARES_METHOD → py2to3.moves.collections.MutableSequence.extend (Runtime class dictionary)
- py2to3.moves.collections.MutableSequence — DECLARES_METHOD → py2to3.moves.collections.MutableSequence.insert (Runtime class dictionary)
- py2to3.moves.collections.MutableSequence — DECLARES_METHOD → py2to3.moves.collections.MutableSequence.pop (Runtime class dictionary)
- py2to3.moves.collections.MutableSequence — DECLARES_METHOD → py2to3.moves.collections.MutableSequence.remove (Runtime class dictionary)
- py2to3.moves.collections.MutableSequence — DECLARES_METHOD → py2to3.moves.collections.MutableSequence.reverse (Runtime class dictionary)
- py2to3.moves.collections.MutableSequence — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- py2to3.moves.collections.MutableSet — DECLARES_METHOD → py2to3.moves.collections.MutableSet.add (Runtime class dictionary)
- py2to3.moves.collections.MutableSet — DECLARES_METHOD → py2to3.moves.collections.MutableSet.clear (Runtime class dictionary)
- py2to3.moves.collections.MutableSet — DECLARES_METHOD → py2to3.moves.collections.MutableSet.discard (Runtime class dictionary)
- py2to3.moves.collections.MutableSet — DECLARES_METHOD → py2to3.moves.collections.MutableSet.pop (Runtime class dictionary)
- py2to3.moves.collections.MutableSet — DECLARES_METHOD → py2to3.moves.collections.MutableSet.remove (Runtime class dictionary)
- py2to3.moves.collections.MutableSet — INHERITS → _abcoll.Set (Runtime class __bases__)
- py2to3.moves.collections.OrderedDict — DECLARES_METHOD → py2to3.moves.collections.OrderedDict._OrderedDict__update (Runtime class dictionary)
- py2to3.moves.collections.OrderedDict — DECLARES_METHOD → py2to3.moves.collections.OrderedDict.clear (Runtime class dictionary)
- py2to3.moves.collections.OrderedDict — DECLARES_METHOD → py2to3.moves.collections.OrderedDict.copy (Runtime class dictionary)
- py2to3.moves.collections.OrderedDict — DECLARES_METHOD → py2to3.moves.collections.OrderedDict.fromkeys (Runtime class dictionary)
- py2to3.moves.collections.OrderedDict — DECLARES_METHOD → py2to3.moves.collections.OrderedDict.items (Runtime class dictionary)
- py2to3.moves.collections.OrderedDict — DECLARES_METHOD → py2to3.moves.collections.OrderedDict.iteritems (Runtime class dictionary)
- py2to3.moves.collections.OrderedDict — DECLARES_METHOD → py2to3.moves.collections.OrderedDict.iterkeys (Runtime class dictionary)
- py2to3.moves.collections.OrderedDict — DECLARES_METHOD → py2to3.moves.collections.OrderedDict.itervalues (Runtime class dictionary)
- py2to3.moves.collections.OrderedDict — DECLARES_METHOD → py2to3.moves.collections.OrderedDict.keys (Runtime class dictionary)
- py2to3.moves.collections.OrderedDict — DECLARES_METHOD → py2to3.moves.collections.OrderedDict.pop (Runtime class dictionary)
- py2to3.moves.collections.OrderedDict — DECLARES_METHOD → py2to3.moves.collections.OrderedDict.popitem (Runtime class dictionary)
- py2to3.moves.collections.OrderedDict — DECLARES_METHOD → py2to3.moves.collections.OrderedDict.setdefault (Runtime class dictionary)
- py2to3.moves.collections.OrderedDict — DECLARES_METHOD → py2to3.moves.collections.OrderedDict.update (Runtime class dictionary)
- py2to3.moves.collections.OrderedDict — DECLARES_METHOD → py2to3.moves.collections.OrderedDict.values (Runtime class dictionary)
- py2to3.moves.collections.OrderedDict — DECLARES_METHOD → py2to3.moves.collections.OrderedDict.viewitems (Runtime class dictionary)
- py2to3.moves.collections.OrderedDict — DECLARES_METHOD → py2to3.moves.collections.OrderedDict.viewkeys (Runtime class dictionary)
- py2to3.moves.collections.OrderedDict — DECLARES_METHOD → py2to3.moves.collections.OrderedDict.viewvalues (Runtime class dictionary)
- py2to3.moves.collections.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- py2to3.moves.collections.Sequence — DECLARES_METHOD → py2to3.moves.collections.Sequence.count (Runtime class dictionary)
- py2to3.moves.collections.Sequence — DECLARES_METHOD → py2to3.moves.collections.Sequence.index (Runtime class dictionary)
- py2to3.moves.collections.Sequence — INHERITS → _abcoll.Container (Runtime class __bases__)
- py2to3.moves.collections.Sequence — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- py2to3.moves.collections.Sequence — INHERITS → _abcoll.Sized (Runtime class __bases__)
- py2to3.moves.collections.Set — DECLARES_METHOD → py2to3.moves.collections.Set._from_iterable (Runtime class dictionary)
- py2to3.moves.collections.Set — DECLARES_METHOD → py2to3.moves.collections.Set._hash (Runtime class dictionary)
- py2to3.moves.collections.Set — DECLARES_METHOD → py2to3.moves.collections.Set.isdisjoint (Runtime class dictionary)
- py2to3.moves.collections.Set — INHERITS → _abcoll.Container (Runtime class __bases__)
- py2to3.moves.collections.Set — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- py2to3.moves.collections.Set — INHERITS → _abcoll.Sized (Runtime class __bases__)
- py2to3.moves.collections.Sized — INHERITS → __builtin__.object (Runtime class __bases__)
- py2to3.moves.collections.UserDict — DECLARES_METHOD → py2to3.moves.collections.UserDict.clear (Runtime class dictionary)
- py2to3.moves.collections.UserDict — DECLARES_METHOD → py2to3.moves.collections.UserDict.copy (Runtime class dictionary)
- py2to3.moves.collections.UserDict — DECLARES_METHOD → py2to3.moves.collections.UserDict.fromkeys (Runtime class dictionary)
- py2to3.moves.collections.UserDict — DECLARES_METHOD → py2to3.moves.collections.UserDict.get (Runtime class dictionary)
- py2to3.moves.collections.UserDict — DECLARES_METHOD → py2to3.moves.collections.UserDict.has_key (Runtime class dictionary)
- py2to3.moves.collections.UserDict — DECLARES_METHOD → py2to3.moves.collections.UserDict.items (Runtime class dictionary)
- py2to3.moves.collections.UserDict — DECLARES_METHOD → py2to3.moves.collections.UserDict.iteritems (Runtime class dictionary)
- py2to3.moves.collections.UserDict — DECLARES_METHOD → py2to3.moves.collections.UserDict.iterkeys (Runtime class dictionary)
- py2to3.moves.collections.UserDict — DECLARES_METHOD → py2to3.moves.collections.UserDict.itervalues (Runtime class dictionary)
- py2to3.moves.collections.UserDict — DECLARES_METHOD → py2to3.moves.collections.UserDict.keys (Runtime class dictionary)
- py2to3.moves.collections.UserDict — DECLARES_METHOD → py2to3.moves.collections.UserDict.pop (Runtime class dictionary)
- py2to3.moves.collections.UserDict — DECLARES_METHOD → py2to3.moves.collections.UserDict.popitem (Runtime class dictionary)
- py2to3.moves.collections.UserDict — DECLARES_METHOD → py2to3.moves.collections.UserDict.setdefault (Runtime class dictionary)
- py2to3.moves.collections.UserDict — DECLARES_METHOD → py2to3.moves.collections.UserDict.update (Runtime class dictionary)
- py2to3.moves.collections.UserDict — DECLARES_METHOD → py2to3.moves.collections.UserDict.values (Runtime class dictionary)
- py2to3.moves.collections.UserList — DECLARES_METHOD → py2to3.moves.collections.UserList._UserList__cast (Runtime class dictionary)
- py2to3.moves.collections.UserList — DECLARES_METHOD → py2to3.moves.collections.UserList.append (Runtime class dictionary)
- py2to3.moves.collections.UserList — DECLARES_METHOD → py2to3.moves.collections.UserList.count (Runtime class dictionary)
- py2to3.moves.collections.UserList — DECLARES_METHOD → py2to3.moves.collections.UserList.extend (Runtime class dictionary)
- py2to3.moves.collections.UserList — DECLARES_METHOD → py2to3.moves.collections.UserList.index (Runtime class dictionary)
- py2to3.moves.collections.UserList — DECLARES_METHOD → py2to3.moves.collections.UserList.insert (Runtime class dictionary)
- py2to3.moves.collections.UserList — DECLARES_METHOD → py2to3.moves.collections.UserList.pop (Runtime class dictionary)
- py2to3.moves.collections.UserList — DECLARES_METHOD → py2to3.moves.collections.UserList.remove (Runtime class dictionary)
- py2to3.moves.collections.UserList — DECLARES_METHOD → py2to3.moves.collections.UserList.reverse (Runtime class dictionary)
- py2to3.moves.collections.UserList — DECLARES_METHOD → py2to3.moves.collections.UserList.sort (Runtime class dictionary)
- py2to3.moves.collections.UserList — INHERITS → _abcoll.MutableSequence (Runtime class __bases__)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.capitalize (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.center (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.count (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.decode (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.encode (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.endswith (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.expandtabs (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.find (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.index (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.isalnum (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.isalpha (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.isdecimal (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.isdigit (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.islower (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.isnumeric (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.isspace (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.istitle (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.isupper (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.join (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.ljust (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.lower (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.lstrip (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.partition (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.replace (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.rfind (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.rindex (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.rjust (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.rpartition (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.rsplit (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.rstrip (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.split (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.splitlines (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.startswith (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.strip (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.swapcase (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.title (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.translate (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.upper (Runtime class dictionary)
- py2to3.moves.collections.UserString — DECLARES_METHOD → py2to3.moves.collections.UserString.zfill (Runtime class dictionary)
- py2to3.moves.collections.UserString — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- py2to3.moves.collections.ValuesView — INHERITS → _abcoll.MappingView (Runtime class __bases__)
- py2to3.moves.collections.count — INHERITS → __builtin__.object (Runtime class __bases__)
- py2to3.moves.collections.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- py2to3.moves.collections.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- py2to3.moves.collections — IMPORTS → py2to3.moves.collections.abc (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:28Z | runtime_introspection | Read-only REPL inventory: 155 symbols and 159 relationships.
