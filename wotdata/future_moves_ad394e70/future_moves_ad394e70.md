# future.moves runtime API

- Module: future.moves
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:31Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### future.moves

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "absolute_import", 
    "html", 
    "http", 
    "import_top_level_modules", 
    "itertools", 
    "pickle", 
    "queue", 
    "sys", 
    "urllib"
  ]
}

### future.moves.import_top_level_modules

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/standard_library/__init__.py", 
    "first_line": 815, 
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

- future.moves — IMPORTS → future.moves.html (Runtime module namespace reference)
- future.moves — IMPORTS → future.moves.http (Runtime module namespace reference)
- future.moves — IMPORTS → future.moves.itertools (Runtime module namespace reference)
- future.moves — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- future.moves — IMPORTS → future.moves.queue (Runtime module namespace reference)
- future.moves — IMPORTS → future.moves.urllib (Runtime module namespace reference)
- future.moves — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:31Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 7 relationships.
