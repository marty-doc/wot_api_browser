# gui.platform.base.settings runtime API

- Module: gui.platform.base.settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:36Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.platform.base.settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ACCEPTED_HTTP_CODES", 
    "CONTENT_WAITING", 
    "POLLING_PERIOD", 
    "POLLING_REQUEST_TIMEOUT", 
    "REQUEST_TIMEOUT", 
    "SOLVE_POW_TIMEOUT", 
    "httplib"
  ]
}

### gui.platform.base.settings.CONTENT_WAITING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.platform.base.settings.POLLING_PERIOD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.platform.base.settings.POLLING_REQUEST_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.platform.base.settings.REQUEST_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.platform.base.settings.SOLVE_POW_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.platform.base.settings — IMPORTS → httplib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:36Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 1 relationships.
