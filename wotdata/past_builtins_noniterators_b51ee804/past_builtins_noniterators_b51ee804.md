# past.builtins.noniterators runtime API

- Module: past.builtins.noniterators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:11Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### past.builtins.noniterators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "PY3", 
    "absolute_import", 
    "basestring", 
    "chain", 
    "division", 
    "filter", 
    "flatmap", 
    "itertools", 
    "map", 
    "print_function", 
    "range", 
    "reduce", 
    "starmap", 
    "zip"
  ]
}

### past.builtins.noniterators.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### past.builtins.noniterators.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### past.builtins.noniterators.chain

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

### past.builtins.noniterators.filter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

Attributes JSON:
{
  "callable": true
}

### past.builtins.noniterators.flatmap

- Kind: function
- Signature: (f, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### past.builtins.noniterators.map

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true
}

### past.builtins.noniterators.range

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

Attributes JSON:
{
  "callable": true
}

### past.builtins.noniterators.reduce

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

### past.builtins.noniterators.starmap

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

### past.builtins.noniterators.zip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]

Return a list of tuples, where each tuple contains the i-th element
from each of the argument sequences.  The returned list is truncated
in length to the length of the shortest argument sequence.

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- past.builtins.noniterators.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- past.builtins.noniterators.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- past.builtins.noniterators.starmap — INHERITS → __builtin__.object (Runtime class __bases__)
- past.builtins.noniterators — IMPORTS → itertools (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:11Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 4 relationships.
