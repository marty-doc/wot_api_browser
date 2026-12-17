# future.moves.html runtime API

- Module: future.moves.html
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:31Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### future.moves.html

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "PY3", 
    "absolute_import", 
    "entities", 
    "escape"
  ]
}

### future.moves.html.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### future.moves.html.escape

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "s", 
      "quote"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/moves/html/__init__.py", 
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

- future.moves.html — IMPORTS → future.moves.html.entities (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:31Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 1 relationships.
