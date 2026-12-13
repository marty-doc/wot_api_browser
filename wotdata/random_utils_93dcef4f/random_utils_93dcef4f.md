# random_utils runtime API

- Module: random_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:32Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### random_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "absolute_import", 
    "bisect", 
    "deepcopy", 
    "division", 
    "getValueWithDeviationInPercent", 
    "itertools", 
    "random", 
    "typing", 
    "wchoices", 
    "weighted_choice", 
    "xrange"
  ]
}

### random_utils.bisect

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

bisect(a, x[, lo[, hi]]) -> index
bisect_right(a, x[, lo[, hi]]) -> index

Return the index where to insert item x in list a, assuming a is sorted.

The return value i is such that all e in a[:i] have e <= x, and all e in
a[i:] have e > x.  So if x already appears in the list, i points just
beyond the rightmost x already there

Optional args lo (default 0) and hi (default len(a)) bound the
slice of a to be searched.


Attributes JSON:
{
  "callable": true
}

### random_utils.deepcopy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### random_utils.getValueWithDeviationInPercent

- Kind: function
- Signature: (value, deviation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### random_utils.wchoices

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ncounts", 
    "nseq"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### random_utils.wchoices.ncounts

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random_utils.wchoices"
}

### random_utils.wchoices.nseq

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "random_utils.wchoices"
}

### random_utils.weighted_choice

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### random_utils.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- random_utils.wchoices — DECLARES_METHOD → random_utils.wchoices.ncounts (Runtime class dictionary)
- random_utils.wchoices — DECLARES_METHOD → random_utils.wchoices.nseq (Runtime class dictionary)
- random_utils.wchoices — INHERITS → __builtin__.object (Runtime class __bases__)
- random_utils.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- random_utils — IMPORTS → itertools (Runtime module namespace reference)
- random_utils — IMPORTS → random (Runtime module namespace reference)
- random_utils — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:32Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 7 relationships.
