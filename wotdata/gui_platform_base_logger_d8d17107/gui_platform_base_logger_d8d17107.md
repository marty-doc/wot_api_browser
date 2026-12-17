# gui.platform.base.logger runtime API

- Module: gui.platform.base.logger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:16Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.platform.base.logger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DEFAULT_NAME", 
    "adapters", 
    "getWithContext"
  ]
}

### gui.platform.base.logger.DEFAULT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.platform.base.logger.getWithContext

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "loggerName", 
      "instance"
    ], 
    "code_flags": 75, 
    "defaults": [
      "PRC", 
      ""
    ], 
    "filename": "scripts/client/gui/platform/base/logger.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.platform.base.logger — IMPORTS → helpers.log.adapters (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:16Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 1 relationships.
