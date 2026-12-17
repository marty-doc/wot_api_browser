# anydbm runtime API

- Module: anydbm
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:19Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### anydbm

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_defaultmod", 
    "_errors", 
    "_mod", 
    "_name", 
    "_names", 
    "error", 
    "open"
  ]
}

### anydbm._name

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### anydbm.open

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "file", 
      "flag", 
      "mode"
    ], 
    "code_flags": 67, 
    "defaults": [
      "r", 
      "438"
    ], 
    "filename": "scripts/common/Lib/anydbm.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- anydbm — IMPORTS → dumbdbm (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:19Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
