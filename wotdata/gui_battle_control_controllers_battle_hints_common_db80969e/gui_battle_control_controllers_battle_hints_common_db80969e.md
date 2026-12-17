# gui.battle_control.controllers.battle_hints.common runtime API

- Module: gui.battle_control.controllers.battle_hints.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:04Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.battle_hints.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT_LOGGER_NAME", 
    "HIDE_ANIMATION_TIMEOUT", 
    "HIGHEST_PRIORITY", 
    "MAX_PRIORITY", 
    "QUEUE_HINTS_MAX_SIZE", 
    "absolute_import", 
    "getLogger", 
    "logging"
  ]
}

### gui.battle_control.controllers.battle_hints.common.DEFAULT_LOGGER_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.battle_hints.common.HIDE_ANIMATION_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.controllers.battle_hints.common.QUEUE_HINTS_MAX_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.battle_hints.common.getLogger

- Kind: function
- Signature: (*names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/common.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.battle_hints.common — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:04Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 1 relationships.
