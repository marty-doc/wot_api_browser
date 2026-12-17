# helpers.log.hooks runtime API

- Module: helpers.log.hooks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:43Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### helpers.log.hooks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ResMgr", 
    "absolute_import", 
    "formatException", 
    "logging", 
    "setupUserExceptionHook", 
    "sys", 
    "traceback"
  ]
}

### helpers.log.hooks.formatException

- Kind: function
- Signature: (excType, excValue, excTraceback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "excType", 
      "excValue", 
      "excTraceback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/log/hooks.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.log.hooks.setupUserExceptionHook

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/log/hooks.py", 
    "first_line": 30, 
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

- helpers.log.hooks — IMPORTS → ResMgr (Runtime module namespace reference)
- helpers.log.hooks — IMPORTS → logging (Runtime module namespace reference)
- helpers.log.hooks — IMPORTS → sys (Runtime module namespace reference)
- helpers.log.hooks — IMPORTS → traceback (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:43Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 4 relationships.
