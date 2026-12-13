# collections runtime API

- Module: collections
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:36:49Z
- Symbols: 84
- Resources: 0

## Runtime symbols

### collections

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "Callable", 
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
    "Sequence", 
    "Set", 
    "Sized", 
    "ValuesView", 
    "_abcoll", 
    "_chain", 
    "_class_template", 
    "_eq", 
    "_field_template", 
    "_get_ident", 
    "_heapq", 
    "_imap", 
    "_iskeyword", 
    "_itemgetter", 
    "_repeat", 
    "_repr_template", 
    "_starmap", 
    "_sys", 
    "defaultdict", 
    "deque", 
    "namedtuple"
  ]
}

### collections.Callable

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

### collections.Container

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

### collections.Counter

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

### collections.Counter.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Counter"
}

### collections.Counter.elements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Counter"
}

### collections.Counter.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Counter"
}

### collections.Counter.most_common

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Counter"
}

### collections.Counter.subtract

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Counter"
}

### collections.Counter.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Counter"
}

### collections.Hashable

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

### collections.ItemsView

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

### collections.ItemsView._from_iterable

- Kind: method
- Signature: (self, it)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.ItemsView"
}

### collections.Iterable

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

### collections.Iterator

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

### collections.Iterator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Iterator"
}

### collections.KeysView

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

### collections.KeysView._from_iterable

- Kind: method
- Signature: (self, it)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.KeysView"
}

### collections.Mapping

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

### collections.Mapping.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Mapping"
}

### collections.Mapping.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Mapping"
}

### collections.Mapping.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Mapping"
}

### collections.Mapping.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Mapping"
}

### collections.Mapping.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Mapping"
}

### collections.Mapping.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Mapping"
}

### collections.Mapping.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Mapping"
}

### collections.MappingView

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

### collections.MutableMapping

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

### collections.MutableMapping.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableMapping"
}

### collections.MutableMapping.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableMapping"
}

### collections.MutableMapping.popitem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableMapping"
}

### collections.MutableMapping.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableMapping"
}

### collections.MutableMapping.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableMapping"
}

### collections.MutableSequence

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

### collections.MutableSequence.append

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableSequence"
}

### collections.MutableSequence.extend

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableSequence"
}

### collections.MutableSequence.insert

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableSequence"
}

### collections.MutableSequence.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableSequence"
}

### collections.MutableSequence.remove

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableSequence"
}

### collections.MutableSequence.reverse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableSequence"
}

### collections.MutableSet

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

### collections.MutableSet.add

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableSet"
}

### collections.MutableSet.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableSet"
}

### collections.MutableSet.discard

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableSet"
}

### collections.MutableSet.pop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableSet"
}

### collections.MutableSet.remove

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.MutableSet"
}

### collections.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### collections.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict"
}

### collections.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict"
}

### collections.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict"
}

### collections.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict"
}

### collections.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict"
}

### collections.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict"
}

### collections.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict"
}

### collections.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict"
}

### collections.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict"
}

### collections.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict"
}

### collections.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict"
}

### collections.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict"
}

### collections.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict"
}

### collections.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.OrderedDict"
}

### collections.Sequence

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

### collections.Sequence.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Sequence"
}

### collections.Sequence.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Sequence"
}

### collections.Set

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

### collections.Set._from_iterable

- Kind: method
- Signature: (cls, it)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Set"
}

### collections.Set._hash

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Set"
}

### collections.Set.isdisjoint

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "collections.Set"
}

### collections.Sized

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

### collections.ValuesView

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

### collections._chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### collections._class_template

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### collections._eq

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

eq(a, b) -- Same as a==b.

Attributes JSON:
{
  "callable": true
}

### collections._field_template

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### collections._get_ident

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

get_ident() -> integer

Return a non-zero integer that uniquely identifies the current thread
amongst other threads that exist simultaneously.
This may be used to identify per-thread resources.
Even though on some platforms threads identities may appear to be
allocated consecutive numbers starting at 1, this behavior should not
be relied upon, and the number should be seen purely as a magic cookie.
A thread's identity may be reused for another thread after it exits.

Attributes JSON:
{
  "callable": true
}

### collections._imap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

imap(func, *iterables) --> imap object

Make an iterator that computes the function using arguments from
each of the iterables.  Like map() except that it returns
an iterator instead of a list and that it stops when the shortest
iterable is exhausted instead of filling in None for shorter
iterables.

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### collections._iskeyword

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

x.__contains__(y) <==> y in x.

Attributes JSON:
{
  "callable": true
}

### collections._itemgetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

itemgetter(item, ...) --> itemgetter object

Return a callable object that fetches the given item(s) from its operand.
After f = itemgetter(2), the call f(r) returns r[2].
After g = itemgetter(2, 5, 3), the call g(r) returns (r[2], r[5], r[3])

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### collections._repeat

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

repeat(object [,times]) -> create an iterator which returns the object
for the specified number of times.  If not specified, returns the object
endlessly.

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

### collections._repr_template

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### collections._starmap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

starmap(function, sequence) --> starmap object

Return an iterator whose values are returned from the function evaluated
with an argument tuple taken from the given sequence.

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### collections.defaultdict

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

### collections.deque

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

### collections.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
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

- collections.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- collections.Container — INHERITS → __builtin__.object (Runtime class __bases__)
- collections.Counter — DECLARES_METHOD → collections.Counter.copy (Runtime class dictionary)
- collections.Counter — DECLARES_METHOD → collections.Counter.elements (Runtime class dictionary)
- collections.Counter — DECLARES_METHOD → collections.Counter.fromkeys (Runtime class dictionary)
- collections.Counter — DECLARES_METHOD → collections.Counter.most_common (Runtime class dictionary)
- collections.Counter — DECLARES_METHOD → collections.Counter.subtract (Runtime class dictionary)
- collections.Counter — DECLARES_METHOD → collections.Counter.update (Runtime class dictionary)
- collections.Counter — INHERITS → __builtin__.dict (Runtime class __bases__)
- collections.Hashable — INHERITS → __builtin__.object (Runtime class __bases__)
- collections.ItemsView — DECLARES_METHOD → collections.ItemsView._from_iterable (Runtime class dictionary)
- collections.ItemsView — INHERITS → _abcoll.MappingView (Runtime class __bases__)
- collections.ItemsView — INHERITS → _abcoll.Set (Runtime class __bases__)
- collections.Iterable — INHERITS → __builtin__.object (Runtime class __bases__)
- collections.Iterator — DECLARES_METHOD → collections.Iterator.next (Runtime class dictionary)
- collections.Iterator — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- collections.KeysView — DECLARES_METHOD → collections.KeysView._from_iterable (Runtime class dictionary)
- collections.KeysView — INHERITS → _abcoll.MappingView (Runtime class __bases__)
- collections.KeysView — INHERITS → _abcoll.Set (Runtime class __bases__)
- collections.MappingView — INHERITS → _abcoll.Sized (Runtime class __bases__)
- collections.Mapping — DECLARES_METHOD → collections.Mapping.get (Runtime class dictionary)
- collections.Mapping — DECLARES_METHOD → collections.Mapping.items (Runtime class dictionary)
- collections.Mapping — DECLARES_METHOD → collections.Mapping.iteritems (Runtime class dictionary)
- collections.Mapping — DECLARES_METHOD → collections.Mapping.iterkeys (Runtime class dictionary)
- collections.Mapping — DECLARES_METHOD → collections.Mapping.itervalues (Runtime class dictionary)
- collections.Mapping — DECLARES_METHOD → collections.Mapping.keys (Runtime class dictionary)
- collections.Mapping — DECLARES_METHOD → collections.Mapping.values (Runtime class dictionary)
- collections.Mapping — INHERITS → _abcoll.Container (Runtime class __bases__)
- collections.Mapping — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- collections.Mapping — INHERITS → _abcoll.Sized (Runtime class __bases__)
- collections.MutableMapping — DECLARES_METHOD → collections.MutableMapping.clear (Runtime class dictionary)
- collections.MutableMapping — DECLARES_METHOD → collections.MutableMapping.pop (Runtime class dictionary)
- collections.MutableMapping — DECLARES_METHOD → collections.MutableMapping.popitem (Runtime class dictionary)
- collections.MutableMapping — DECLARES_METHOD → collections.MutableMapping.setdefault (Runtime class dictionary)
- collections.MutableMapping — DECLARES_METHOD → collections.MutableMapping.update (Runtime class dictionary)
- collections.MutableMapping — INHERITS → _abcoll.Mapping (Runtime class __bases__)
- collections.MutableSequence — DECLARES_METHOD → collections.MutableSequence.append (Runtime class dictionary)
- collections.MutableSequence — DECLARES_METHOD → collections.MutableSequence.extend (Runtime class dictionary)
- collections.MutableSequence — DECLARES_METHOD → collections.MutableSequence.insert (Runtime class dictionary)
- collections.MutableSequence — DECLARES_METHOD → collections.MutableSequence.pop (Runtime class dictionary)
- collections.MutableSequence — DECLARES_METHOD → collections.MutableSequence.remove (Runtime class dictionary)
- collections.MutableSequence — DECLARES_METHOD → collections.MutableSequence.reverse (Runtime class dictionary)
- collections.MutableSequence — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- collections.MutableSet — DECLARES_METHOD → collections.MutableSet.add (Runtime class dictionary)
- collections.MutableSet — DECLARES_METHOD → collections.MutableSet.clear (Runtime class dictionary)
- collections.MutableSet — DECLARES_METHOD → collections.MutableSet.discard (Runtime class dictionary)
- collections.MutableSet — DECLARES_METHOD → collections.MutableSet.pop (Runtime class dictionary)
- collections.MutableSet — DECLARES_METHOD → collections.MutableSet.remove (Runtime class dictionary)
- collections.MutableSet — INHERITS → _abcoll.Set (Runtime class __bases__)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.clear (Runtime class dictionary)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.copy (Runtime class dictionary)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.fromkeys (Runtime class dictionary)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.items (Runtime class dictionary)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.iteritems (Runtime class dictionary)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.iterkeys (Runtime class dictionary)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.itervalues (Runtime class dictionary)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.keys (Runtime class dictionary)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.move_to_end (Runtime class dictionary)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.pop (Runtime class dictionary)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.popitem (Runtime class dictionary)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.setdefault (Runtime class dictionary)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.update (Runtime class dictionary)
- collections.OrderedDict — DECLARES_METHOD → collections.OrderedDict.values (Runtime class dictionary)
- collections.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- collections.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- collections.Sequence — DECLARES_METHOD → collections.Sequence.count (Runtime class dictionary)
- collections.Sequence — DECLARES_METHOD → collections.Sequence.index (Runtime class dictionary)
- collections.Sequence — INHERITS → _abcoll.Container (Runtime class __bases__)
- collections.Sequence — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- collections.Sequence — INHERITS → _abcoll.Sized (Runtime class __bases__)
- collections.Set — DECLARES_METHOD → collections.Set._from_iterable (Runtime class dictionary)
- collections.Set — DECLARES_METHOD → collections.Set._hash (Runtime class dictionary)
- collections.Set — DECLARES_METHOD → collections.Set.isdisjoint (Runtime class dictionary)
- collections.Set — INHERITS → _abcoll.Container (Runtime class __bases__)
- collections.Set — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- collections.Set — INHERITS → _abcoll.Sized (Runtime class __bases__)
- collections.Sized — INHERITS → __builtin__.object (Runtime class __bases__)
- collections.ValuesView — INHERITS → _abcoll.MappingView (Runtime class __bases__)
- collections._chain — INHERITS → __builtin__.object (Runtime class __bases__)
- collections._imap — INHERITS → __builtin__.object (Runtime class __bases__)
- collections._itemgetter — INHERITS → __builtin__.object (Runtime class __bases__)
- collections._repeat — INHERITS → __builtin__.object (Runtime class __bases__)
- collections._starmap — INHERITS → __builtin__.object (Runtime class __bases__)
- collections.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- collections.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- collections — IMPORTS → _abcoll (Runtime module namespace reference)
- collections — IMPORTS → heapq (Runtime module namespace reference)
- collections — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:36:49Z | runtime_introspection | Read-only REPL inventory: 84 symbols and 88 relationships.
