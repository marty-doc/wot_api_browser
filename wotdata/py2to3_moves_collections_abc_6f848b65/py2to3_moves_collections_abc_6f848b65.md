# py2to3.moves.collections.abc runtime API

- Module: py2to3.moves.collections.abc
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:28Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### py2to3.moves.collections.abc

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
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
    "PY3", 
    "Sequence", 
    "Set", 
    "Sized", 
    "absolute_import"
  ]
}

### py2to3.moves.collections.abc.Callable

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

### py2to3.moves.collections.abc.Container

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

### py2to3.moves.collections.abc.Hashable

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

### py2to3.moves.collections.abc.ItemsView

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

### py2to3.moves.collections.abc.ItemsView._from_iterable

- Kind: method
- Signature: (self, it)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.ItemsView"
}

### py2to3.moves.collections.abc.Iterable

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

### py2to3.moves.collections.abc.Iterator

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

### py2to3.moves.collections.abc.Iterator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.Iterator"
}

### py2to3.moves.collections.abc.KeysView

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

### py2to3.moves.collections.abc.KeysView._from_iterable

- Kind: method
- Signature: (self, it)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.KeysView"
}

### py2to3.moves.collections.abc.Mapping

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

### py2to3.moves.collections.abc.Mapping.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.Mapping"
}

### py2to3.moves.collections.abc.Mapping.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.Mapping"
}

### py2to3.moves.collections.abc.Mapping.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.Mapping"
}

### py2to3.moves.collections.abc.Mapping.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.Mapping"
}

### py2to3.moves.collections.abc.Mapping.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.Mapping"
}

### py2to3.moves.collections.abc.Mapping.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.Mapping"
}

### py2to3.moves.collections.abc.Mapping.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.Mapping"
}

### py2to3.moves.collections.abc.MappingView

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

### py2to3.moves.collections.abc.MutableMapping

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

### py2to3.moves.collections.abc.MutableMapping.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.MutableMapping"
}

### py2to3.moves.collections.abc.MutableMapping.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.MutableMapping"
}

### py2to3.moves.collections.abc.MutableMapping.popitem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.MutableMapping"
}

### py2to3.moves.collections.abc.MutableMapping.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.MutableMapping"
}

### py2to3.moves.collections.abc.MutableMapping.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.MutableMapping"
}

### py2to3.moves.collections.abc.MutableSequence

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

### py2to3.moves.collections.abc.MutableSequence.append

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.MutableSequence"
}

### py2to3.moves.collections.abc.MutableSequence.extend

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.MutableSequence"
}

### py2to3.moves.collections.abc.MutableSequence.insert

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.MutableSequence"
}

### py2to3.moves.collections.abc.MutableSequence.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.MutableSequence"
}

### py2to3.moves.collections.abc.MutableSequence.remove

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.MutableSequence"
}

### py2to3.moves.collections.abc.MutableSequence.reverse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.MutableSequence"
}

### py2to3.moves.collections.abc.MutableSet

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

### py2to3.moves.collections.abc.MutableSet.add

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.MutableSet"
}

### py2to3.moves.collections.abc.MutableSet.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.MutableSet"
}

### py2to3.moves.collections.abc.MutableSet.discard

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.MutableSet"
}

### py2to3.moves.collections.abc.MutableSet.pop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.MutableSet"
}

### py2to3.moves.collections.abc.MutableSet.remove

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.MutableSet"
}

### py2to3.moves.collections.abc.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### py2to3.moves.collections.abc.Sequence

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

### py2to3.moves.collections.abc.Sequence.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.Sequence"
}

### py2to3.moves.collections.abc.Sequence.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.Sequence"
}

### py2to3.moves.collections.abc.Set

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

### py2to3.moves.collections.abc.Set._from_iterable

- Kind: method
- Signature: (cls, it)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.Set"
}

### py2to3.moves.collections.abc.Set._hash

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.Set"
}

### py2to3.moves.collections.abc.Set.isdisjoint

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "py2to3.moves.collections.abc.Set"
}

### py2to3.moves.collections.abc.Sized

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- py2to3.moves.collections.abc.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- py2to3.moves.collections.abc.Container — INHERITS → __builtin__.object (Runtime class __bases__)
- py2to3.moves.collections.abc.Hashable — INHERITS → __builtin__.object (Runtime class __bases__)
- py2to3.moves.collections.abc.ItemsView — DECLARES_METHOD → py2to3.moves.collections.abc.ItemsView._from_iterable (Runtime class dictionary)
- py2to3.moves.collections.abc.ItemsView — INHERITS → _abcoll.MappingView (Runtime class __bases__)
- py2to3.moves.collections.abc.ItemsView — INHERITS → _abcoll.Set (Runtime class __bases__)
- py2to3.moves.collections.abc.Iterable — INHERITS → __builtin__.object (Runtime class __bases__)
- py2to3.moves.collections.abc.Iterator — DECLARES_METHOD → py2to3.moves.collections.abc.Iterator.next (Runtime class dictionary)
- py2to3.moves.collections.abc.Iterator — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- py2to3.moves.collections.abc.KeysView — DECLARES_METHOD → py2to3.moves.collections.abc.KeysView._from_iterable (Runtime class dictionary)
- py2to3.moves.collections.abc.KeysView — INHERITS → _abcoll.MappingView (Runtime class __bases__)
- py2to3.moves.collections.abc.KeysView — INHERITS → _abcoll.Set (Runtime class __bases__)
- py2to3.moves.collections.abc.MappingView — INHERITS → _abcoll.Sized (Runtime class __bases__)
- py2to3.moves.collections.abc.Mapping — DECLARES_METHOD → py2to3.moves.collections.abc.Mapping.get (Runtime class dictionary)
- py2to3.moves.collections.abc.Mapping — DECLARES_METHOD → py2to3.moves.collections.abc.Mapping.items (Runtime class dictionary)
- py2to3.moves.collections.abc.Mapping — DECLARES_METHOD → py2to3.moves.collections.abc.Mapping.iteritems (Runtime class dictionary)
- py2to3.moves.collections.abc.Mapping — DECLARES_METHOD → py2to3.moves.collections.abc.Mapping.iterkeys (Runtime class dictionary)
- py2to3.moves.collections.abc.Mapping — DECLARES_METHOD → py2to3.moves.collections.abc.Mapping.itervalues (Runtime class dictionary)
- py2to3.moves.collections.abc.Mapping — DECLARES_METHOD → py2to3.moves.collections.abc.Mapping.keys (Runtime class dictionary)
- py2to3.moves.collections.abc.Mapping — DECLARES_METHOD → py2to3.moves.collections.abc.Mapping.values (Runtime class dictionary)
- py2to3.moves.collections.abc.Mapping — INHERITS → _abcoll.Container (Runtime class __bases__)
- py2to3.moves.collections.abc.Mapping — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- py2to3.moves.collections.abc.Mapping — INHERITS → _abcoll.Sized (Runtime class __bases__)
- py2to3.moves.collections.abc.MutableMapping — DECLARES_METHOD → py2to3.moves.collections.abc.MutableMapping.clear (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableMapping — DECLARES_METHOD → py2to3.moves.collections.abc.MutableMapping.pop (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableMapping — DECLARES_METHOD → py2to3.moves.collections.abc.MutableMapping.popitem (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableMapping — DECLARES_METHOD → py2to3.moves.collections.abc.MutableMapping.setdefault (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableMapping — DECLARES_METHOD → py2to3.moves.collections.abc.MutableMapping.update (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableMapping — INHERITS → _abcoll.Mapping (Runtime class __bases__)
- py2to3.moves.collections.abc.MutableSequence — DECLARES_METHOD → py2to3.moves.collections.abc.MutableSequence.append (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableSequence — DECLARES_METHOD → py2to3.moves.collections.abc.MutableSequence.extend (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableSequence — DECLARES_METHOD → py2to3.moves.collections.abc.MutableSequence.insert (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableSequence — DECLARES_METHOD → py2to3.moves.collections.abc.MutableSequence.pop (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableSequence — DECLARES_METHOD → py2to3.moves.collections.abc.MutableSequence.remove (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableSequence — DECLARES_METHOD → py2to3.moves.collections.abc.MutableSequence.reverse (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableSequence — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- py2to3.moves.collections.abc.MutableSet — DECLARES_METHOD → py2to3.moves.collections.abc.MutableSet.add (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableSet — DECLARES_METHOD → py2to3.moves.collections.abc.MutableSet.clear (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableSet — DECLARES_METHOD → py2to3.moves.collections.abc.MutableSet.discard (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableSet — DECLARES_METHOD → py2to3.moves.collections.abc.MutableSet.pop (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableSet — DECLARES_METHOD → py2to3.moves.collections.abc.MutableSet.remove (Runtime class dictionary)
- py2to3.moves.collections.abc.MutableSet — INHERITS → _abcoll.Set (Runtime class __bases__)
- py2to3.moves.collections.abc.Sequence — DECLARES_METHOD → py2to3.moves.collections.abc.Sequence.count (Runtime class dictionary)
- py2to3.moves.collections.abc.Sequence — DECLARES_METHOD → py2to3.moves.collections.abc.Sequence.index (Runtime class dictionary)
- py2to3.moves.collections.abc.Sequence — INHERITS → _abcoll.Container (Runtime class __bases__)
- py2to3.moves.collections.abc.Sequence — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- py2to3.moves.collections.abc.Sequence — INHERITS → _abcoll.Sized (Runtime class __bases__)
- py2to3.moves.collections.abc.Set — DECLARES_METHOD → py2to3.moves.collections.abc.Set._from_iterable (Runtime class dictionary)
- py2to3.moves.collections.abc.Set — DECLARES_METHOD → py2to3.moves.collections.abc.Set._hash (Runtime class dictionary)
- py2to3.moves.collections.abc.Set — DECLARES_METHOD → py2to3.moves.collections.abc.Set.isdisjoint (Runtime class dictionary)
- py2to3.moves.collections.abc.Set — INHERITS → _abcoll.Container (Runtime class __bases__)
- py2to3.moves.collections.abc.Set — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- py2to3.moves.collections.abc.Set — INHERITS → _abcoll.Sized (Runtime class __bases__)
- py2to3.moves.collections.abc.Sized — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:28Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 54 relationships.
