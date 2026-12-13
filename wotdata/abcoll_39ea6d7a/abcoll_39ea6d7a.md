# _abcoll runtime API

- Module: _abcoll
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:30Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### _abcoll

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "ABCMeta", 
    "Callable", 
    "Container", 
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
    "Sequence", 
    "Set", 
    "Sized", 
    "ValuesView", 
    "_hasattr", 
    "abstractmethod", 
    "sys"
  ]
}

### _abcoll.ABCMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_invalidation_counter", 
    "_dump_registry", 
    "register"
  ], 
  "bases": [
    "__builtin__.type"
  ]
}

### _abcoll.ABCMeta._dump_registry

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.ABCMeta"
}

### _abcoll.ABCMeta.register

- Kind: method
- Signature: (cls, subclass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.ABCMeta"
}

### _abcoll.Callable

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

### _abcoll.Container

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

### _abcoll.Hashable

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

### _abcoll.ItemsView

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

### _abcoll.ItemsView._from_iterable

- Kind: method
- Signature: (self, it)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.ItemsView"
}

### _abcoll.Iterable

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

### _abcoll.Iterator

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

### _abcoll.Iterator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.Iterator"
}

### _abcoll.KeysView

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

### _abcoll.KeysView._from_iterable

- Kind: method
- Signature: (self, it)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.KeysView"
}

### _abcoll.Mapping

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

### _abcoll.Mapping.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.Mapping"
}

### _abcoll.Mapping.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.Mapping"
}

### _abcoll.Mapping.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.Mapping"
}

### _abcoll.Mapping.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.Mapping"
}

### _abcoll.Mapping.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.Mapping"
}

### _abcoll.Mapping.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.Mapping"
}

### _abcoll.Mapping.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.Mapping"
}

### _abcoll.MappingView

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

### _abcoll.MutableMapping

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

### _abcoll.MutableMapping.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.MutableMapping"
}

### _abcoll.MutableMapping.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.MutableMapping"
}

### _abcoll.MutableMapping.popitem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.MutableMapping"
}

### _abcoll.MutableMapping.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.MutableMapping"
}

### _abcoll.MutableMapping.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.MutableMapping"
}

### _abcoll.MutableSequence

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

### _abcoll.MutableSequence.append

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.MutableSequence"
}

### _abcoll.MutableSequence.extend

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.MutableSequence"
}

### _abcoll.MutableSequence.insert

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.MutableSequence"
}

### _abcoll.MutableSequence.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.MutableSequence"
}

### _abcoll.MutableSequence.remove

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.MutableSequence"
}

### _abcoll.MutableSequence.reverse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.MutableSequence"
}

### _abcoll.MutableSet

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

### _abcoll.MutableSet.add

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.MutableSet"
}

### _abcoll.MutableSet.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.MutableSet"
}

### _abcoll.MutableSet.discard

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.MutableSet"
}

### _abcoll.MutableSet.pop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.MutableSet"
}

### _abcoll.MutableSet.remove

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.MutableSet"
}

### _abcoll.Sequence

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

### _abcoll.Sequence.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.Sequence"
}

### _abcoll.Sequence.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.Sequence"
}

### _abcoll.Set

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

### _abcoll.Set._from_iterable

- Kind: method
- Signature: (cls, it)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.Set"
}

### _abcoll.Set._hash

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.Set"
}

### _abcoll.Set.isdisjoint

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "_abcoll.Set"
}

### _abcoll.Sized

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

### _abcoll.ValuesView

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

### _abcoll._hasattr

- Kind: function
- Signature: (C, attr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### _abcoll.abstractmethod

- Kind: function
- Signature: (funcobj)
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

- _abcoll.ABCMeta — DECLARES_METHOD → _abcoll.ABCMeta._dump_registry (Runtime class dictionary)
- _abcoll.ABCMeta — DECLARES_METHOD → _abcoll.ABCMeta.register (Runtime class dictionary)
- _abcoll.ABCMeta — INHERITS → __builtin__.type (Runtime class __bases__)
- _abcoll.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- _abcoll.Container — INHERITS → __builtin__.object (Runtime class __bases__)
- _abcoll.Hashable — INHERITS → __builtin__.object (Runtime class __bases__)
- _abcoll.ItemsView — DECLARES_METHOD → _abcoll.ItemsView._from_iterable (Runtime class dictionary)
- _abcoll.ItemsView — INHERITS → _abcoll.MappingView (Runtime class __bases__)
- _abcoll.ItemsView — INHERITS → _abcoll.Set (Runtime class __bases__)
- _abcoll.Iterable — INHERITS → __builtin__.object (Runtime class __bases__)
- _abcoll.Iterator — DECLARES_METHOD → _abcoll.Iterator.next (Runtime class dictionary)
- _abcoll.Iterator — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- _abcoll.KeysView — DECLARES_METHOD → _abcoll.KeysView._from_iterable (Runtime class dictionary)
- _abcoll.KeysView — INHERITS → _abcoll.MappingView (Runtime class __bases__)
- _abcoll.KeysView — INHERITS → _abcoll.Set (Runtime class __bases__)
- _abcoll.MappingView — INHERITS → _abcoll.Sized (Runtime class __bases__)
- _abcoll.Mapping — DECLARES_METHOD → _abcoll.Mapping.get (Runtime class dictionary)
- _abcoll.Mapping — DECLARES_METHOD → _abcoll.Mapping.items (Runtime class dictionary)
- _abcoll.Mapping — DECLARES_METHOD → _abcoll.Mapping.iteritems (Runtime class dictionary)
- _abcoll.Mapping — DECLARES_METHOD → _abcoll.Mapping.iterkeys (Runtime class dictionary)
- _abcoll.Mapping — DECLARES_METHOD → _abcoll.Mapping.itervalues (Runtime class dictionary)
- _abcoll.Mapping — DECLARES_METHOD → _abcoll.Mapping.keys (Runtime class dictionary)
- _abcoll.Mapping — DECLARES_METHOD → _abcoll.Mapping.values (Runtime class dictionary)
- _abcoll.Mapping — INHERITS → _abcoll.Container (Runtime class __bases__)
- _abcoll.Mapping — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- _abcoll.Mapping — INHERITS → _abcoll.Sized (Runtime class __bases__)
- _abcoll.MutableMapping — DECLARES_METHOD → _abcoll.MutableMapping.clear (Runtime class dictionary)
- _abcoll.MutableMapping — DECLARES_METHOD → _abcoll.MutableMapping.pop (Runtime class dictionary)
- _abcoll.MutableMapping — DECLARES_METHOD → _abcoll.MutableMapping.popitem (Runtime class dictionary)
- _abcoll.MutableMapping — DECLARES_METHOD → _abcoll.MutableMapping.setdefault (Runtime class dictionary)
- _abcoll.MutableMapping — DECLARES_METHOD → _abcoll.MutableMapping.update (Runtime class dictionary)
- _abcoll.MutableMapping — INHERITS → _abcoll.Mapping (Runtime class __bases__)
- _abcoll.MutableSequence — DECLARES_METHOD → _abcoll.MutableSequence.append (Runtime class dictionary)
- _abcoll.MutableSequence — DECLARES_METHOD → _abcoll.MutableSequence.extend (Runtime class dictionary)
- _abcoll.MutableSequence — DECLARES_METHOD → _abcoll.MutableSequence.insert (Runtime class dictionary)
- _abcoll.MutableSequence — DECLARES_METHOD → _abcoll.MutableSequence.pop (Runtime class dictionary)
- _abcoll.MutableSequence — DECLARES_METHOD → _abcoll.MutableSequence.remove (Runtime class dictionary)
- _abcoll.MutableSequence — DECLARES_METHOD → _abcoll.MutableSequence.reverse (Runtime class dictionary)
- _abcoll.MutableSequence — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- _abcoll.MutableSet — DECLARES_METHOD → _abcoll.MutableSet.add (Runtime class dictionary)
- _abcoll.MutableSet — DECLARES_METHOD → _abcoll.MutableSet.clear (Runtime class dictionary)
- _abcoll.MutableSet — DECLARES_METHOD → _abcoll.MutableSet.discard (Runtime class dictionary)
- _abcoll.MutableSet — DECLARES_METHOD → _abcoll.MutableSet.pop (Runtime class dictionary)
- _abcoll.MutableSet — DECLARES_METHOD → _abcoll.MutableSet.remove (Runtime class dictionary)
- _abcoll.MutableSet — INHERITS → _abcoll.Set (Runtime class __bases__)
- _abcoll.Sequence — DECLARES_METHOD → _abcoll.Sequence.count (Runtime class dictionary)
- _abcoll.Sequence — DECLARES_METHOD → _abcoll.Sequence.index (Runtime class dictionary)
- _abcoll.Sequence — INHERITS → _abcoll.Container (Runtime class __bases__)
- _abcoll.Sequence — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- _abcoll.Sequence — INHERITS → _abcoll.Sized (Runtime class __bases__)
- _abcoll.Set — DECLARES_METHOD → _abcoll.Set._from_iterable (Runtime class dictionary)
- _abcoll.Set — DECLARES_METHOD → _abcoll.Set._hash (Runtime class dictionary)
- _abcoll.Set — DECLARES_METHOD → _abcoll.Set.isdisjoint (Runtime class dictionary)
- _abcoll.Set — INHERITS → _abcoll.Container (Runtime class __bases__)
- _abcoll.Set — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- _abcoll.Set — INHERITS → _abcoll.Sized (Runtime class __bases__)
- _abcoll.Sized — INHERITS → __builtin__.object (Runtime class __bases__)
- _abcoll.ValuesView — INHERITS → _abcoll.MappingView (Runtime class __bases__)
- _abcoll — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:36:56Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 59 relationships.
