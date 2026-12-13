# repr runtime API

- Module: repr
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:35Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### repr

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "Repr", 
    "_possibly_sorted", 
    "aRepr", 
    "islice", 
    "repr"
  ]
}

### repr.Repr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_repr_iterable", 
    "repr", 
    "repr1", 
    "repr_array", 
    "repr_deque", 
    "repr_dict", 
    "repr_frozenset", 
    "repr_instance", 
    "repr_list", 
    "repr_long", 
    "repr_set", 
    "repr_str", 
    "repr_tuple"
  ], 
  "bases": []
}

### repr.Repr._repr_iterable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "repr.Repr"
}

### repr.Repr.repr

- Kind: method
- Signature: (self, x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "repr.Repr"
}

### repr.Repr.repr1

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "repr.Repr"
}

### repr.Repr.repr_array

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "repr.Repr"
}

### repr.Repr.repr_deque

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "repr.Repr"
}

### repr.Repr.repr_dict

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "repr.Repr"
}

### repr.Repr.repr_frozenset

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "repr.Repr"
}

### repr.Repr.repr_instance

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "repr.Repr"
}

### repr.Repr.repr_list

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "repr.Repr"
}

### repr.Repr.repr_long

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "repr.Repr"
}

### repr.Repr.repr_set

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "repr.Repr"
}

### repr.Repr.repr_str

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "repr.Repr"
}

### repr.Repr.repr_tuple

- Kind: method
- Signature: (self, x, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "repr.Repr"
}

### repr._possibly_sorted

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### repr.islice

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

### repr.repr

- Kind: function
- Signature: (self, x)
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

- repr.Repr — DECLARES_METHOD → repr.Repr._repr_iterable (Runtime class dictionary)
- repr.Repr — DECLARES_METHOD → repr.Repr.repr (Runtime class dictionary)
- repr.Repr — DECLARES_METHOD → repr.Repr.repr1 (Runtime class dictionary)
- repr.Repr — DECLARES_METHOD → repr.Repr.repr_array (Runtime class dictionary)
- repr.Repr — DECLARES_METHOD → repr.Repr.repr_deque (Runtime class dictionary)
- repr.Repr — DECLARES_METHOD → repr.Repr.repr_dict (Runtime class dictionary)
- repr.Repr — DECLARES_METHOD → repr.Repr.repr_frozenset (Runtime class dictionary)
- repr.Repr — DECLARES_METHOD → repr.Repr.repr_instance (Runtime class dictionary)
- repr.Repr — DECLARES_METHOD → repr.Repr.repr_list (Runtime class dictionary)
- repr.Repr — DECLARES_METHOD → repr.Repr.repr_long (Runtime class dictionary)
- repr.Repr — DECLARES_METHOD → repr.Repr.repr_set (Runtime class dictionary)
- repr.Repr — DECLARES_METHOD → repr.Repr.repr_str (Runtime class dictionary)
- repr.Repr — DECLARES_METHOD → repr.Repr.repr_tuple (Runtime class dictionary)
- repr.islice — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:35Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 14 relationships.
