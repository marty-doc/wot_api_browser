# future.types.newrange runtime API

- Module: future.types.newrange
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:44Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### future.types.newrange

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "Iterator", 
    "PY2", 
    "Sequence", 
    "_count", 
    "absolute_import", 
    "count", 
    "islice", 
    "newrange", 
    "range_iterator"
  ]
}

### future.types.newrange.Iterator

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

### future.types.newrange.Iterator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newrange.Iterator"
}

### future.types.newrange.PY2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### future.types.newrange.Sequence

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

### future.types.newrange.Sequence.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newrange.Sequence"
}

### future.types.newrange.Sequence.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newrange.Sequence"
}

### future.types.newrange._count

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

### future.types.newrange.count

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

### future.types.newrange.islice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

islice(iterable, [start,] stop [, step]) --> islice object

Return an iterator whose next() method returns selected values from an
iterable.  If start is specified, will skip all preceding elements;
otherwise, start defaults to zero.  Step defaults to one.  If
specified as another value, step determines how many values are 
skipped between successive calls.  Works like a slice() on a list
but returns an iterator.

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

### future.types.newrange.newrange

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

### future.types.newrange.newrange._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newrange.newrange"
}

### future.types.newrange.newrange.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newrange.newrange"
}

### future.types.newrange.newrange.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newrange.newrange"
}

### future.types.newrange.newrange.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.types.newrange.newrange"
}

### future.types.newrange.newrange.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.types.newrange.newrange"
}

### future.types.newrange.newrange.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.types.newrange.newrange"
}

### future.types.newrange.range_iterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "next"
  ], 
  "bases": [
    "_abcoll.Iterator"
  ]
}

### future.types.newrange.range_iterator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.types.newrange.range_iterator"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- future.types.newrange.Iterator — DECLARES_METHOD → future.types.newrange.Iterator.next (Runtime class dictionary)
- future.types.newrange.Iterator — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- future.types.newrange.Sequence — DECLARES_METHOD → future.types.newrange.Sequence.count (Runtime class dictionary)
- future.types.newrange.Sequence — DECLARES_METHOD → future.types.newrange.Sequence.index (Runtime class dictionary)
- future.types.newrange.Sequence — INHERITS → _abcoll.Container (Runtime class __bases__)
- future.types.newrange.Sequence — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- future.types.newrange.Sequence — INHERITS → _abcoll.Sized (Runtime class __bases__)
- future.types.newrange._count — INHERITS → __builtin__.object (Runtime class __bases__)
- future.types.newrange.count — INHERITS → __builtin__.object (Runtime class __bases__)
- future.types.newrange.islice — INHERITS → __builtin__.object (Runtime class __bases__)
- future.types.newrange.newrange — DECLARES_METHOD → future.types.newrange.newrange._newrange__getitem_slice (Runtime class dictionary)
- future.types.newrange.newrange — DECLARES_METHOD → future.types.newrange.newrange.count (Runtime class dictionary)
- future.types.newrange.newrange — DECLARES_METHOD → future.types.newrange.newrange.index (Runtime class dictionary)
- future.types.newrange.newrange — DECLARES_PROPERTY → future.types.newrange.newrange.start (Runtime property descriptor)
- future.types.newrange.newrange — DECLARES_PROPERTY → future.types.newrange.newrange.step (Runtime property descriptor)
- future.types.newrange.newrange — DECLARES_PROPERTY → future.types.newrange.newrange.stop (Runtime property descriptor)
- future.types.newrange.newrange — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- future.types.newrange.range_iterator — DECLARES_METHOD → future.types.newrange.range_iterator.next (Runtime class dictionary)
- future.types.newrange.range_iterator — INHERITS → _abcoll.Iterator (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:44Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 19 relationships.
