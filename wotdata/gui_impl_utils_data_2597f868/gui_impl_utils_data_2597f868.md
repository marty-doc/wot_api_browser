# gui.impl.utils.data runtime API

- Module: gui.impl.utils.data
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:16Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.impl.utils.data

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "T", 
    "absolute_import", 
    "findIndexes", 
    "findItems", 
    "typing"
  ]
}

### gui.impl.utils.data.findIndexes

- Kind: function
- Signature: (arr, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "arr", 
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/utils/data.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.utils.data.findItems

- Kind: function
- Signature: (arr, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "arr", 
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/utils/data.py", 
    "first_line": 16, 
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

- gui.impl.utils.data — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:16Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 1 relationships.
