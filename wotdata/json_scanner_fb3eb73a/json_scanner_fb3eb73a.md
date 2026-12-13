# json.scanner runtime API

- Module: json.scanner
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:54Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### json.scanner

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "NUMBER_RE", 
    "c_make_scanner", 
    "make_scanner", 
    "py_make_scanner", 
    "re"
  ]
}

### json.scanner.c_make_scanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

JSON scanner object

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "encoding", 
    "object_hook", 
    "object_pairs_hook", 
    "parse_constant", 
    "parse_float", 
    "parse_int", 
    "strict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### json.scanner.make_scanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

JSON scanner object

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "encoding", 
    "object_hook", 
    "object_pairs_hook", 
    "parse_constant", 
    "parse_float", 
    "parse_int", 
    "strict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### json.scanner.py_make_scanner

- Kind: function
- Signature: (context)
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

- json.scanner.c_make_scanner — INHERITS → __builtin__.object (Runtime class __bases__)
- json.scanner.make_scanner — INHERITS → __builtin__.object (Runtime class __bases__)
- json.scanner — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:54Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
