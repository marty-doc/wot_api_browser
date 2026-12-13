# py2to3.backport.inspect runtime API

- Module: py2to3.backport.inspect
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:27Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### py2to3.backport.inspect

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "PY3", 
    "_joinseq", 
    "_strseq", 
    "absolute_import", 
    "formatargspec", 
    "getargspec", 
    "inspect", 
    "lmap"
  ]
}

### py2to3.backport.inspect.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### py2to3.backport.inspect._joinseq

- Kind: function
- Signature: (seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### py2to3.backport.inspect._strseq

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### py2to3.backport.inspect.formatargspec

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### py2to3.backport.inspect.getargspec

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### py2to3.backport.inspect.lmap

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- py2to3.backport.inspect — IMPORTS → inspect (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:27Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 1 relationships.
