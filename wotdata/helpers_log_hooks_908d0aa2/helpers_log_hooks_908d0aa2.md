# helpers.log.hooks runtime API

- Module: helpers.log.hooks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:20Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### helpers.log.hooks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "callable": true
}

### helpers.log.hooks.setupUserExceptionHook

- Kind: function
- Signature: ()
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

- helpers.log.hooks — IMPORTS → ResMgr (Runtime module namespace reference)
- helpers.log.hooks — IMPORTS → logging (Runtime module namespace reference)
- helpers.log.hooks — IMPORTS → sys (Runtime module namespace reference)
- helpers.log.hooks — IMPORTS → traceback (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:20Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 4 relationships.
