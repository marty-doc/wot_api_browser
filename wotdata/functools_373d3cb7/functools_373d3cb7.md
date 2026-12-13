# _functools runtime API

- Module: _functools
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:30Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### _functools

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Tools that operate on functions.

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "partial", 
    "reduce"
  ]
}

### _functools.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### _functools.reduce

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

reduce(function, sequence[, initial]) -> value

Apply a function of two arguments cumulatively to the items of a sequence,
from left to right, so as to reduce the sequence to a single value.
For example, reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates
((((1+2)+3)+4)+5).  If initial is present, it is placed before the items
of the sequence in the calculation, and serves as a default when the
sequence is empty.

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- _functools.partial — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:36:57Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 1 relationships.
