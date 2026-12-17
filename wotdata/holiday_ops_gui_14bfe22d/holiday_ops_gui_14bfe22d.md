# holiday_ops.gui runtime API

- Module: holiday_ops.gui
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:51:35Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### holiday_ops.gui

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "Scaleform", 
    "absolute_import", 
    "battle_control", 
    "battle_results", 
    "game_control", 
    "ho_constants", 
    "impl", 
    "registerHolidayOpsBonuses", 
    "registerHolidayOpsTextFormatters", 
    "server_events", 
    "shared", 
    "shop"
  ]
}

### holiday_ops.gui.registerHolidayOpsBonuses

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/__init__.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.registerHolidayOpsTextFormatters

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/__init__.py", 
    "first_line": 4, 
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

- holiday_ops.gui — IMPORTS → holiday_ops.gui.Scaleform (Runtime module namespace reference)
- holiday_ops.gui — IMPORTS → holiday_ops.gui.battle_control (Runtime module namespace reference)
- holiday_ops.gui — IMPORTS → holiday_ops.gui.battle_results (Runtime module namespace reference)
- holiday_ops.gui — IMPORTS → holiday_ops.gui.game_control (Runtime module namespace reference)
- holiday_ops.gui — IMPORTS → holiday_ops.gui.ho_constants (Runtime module namespace reference)
- holiday_ops.gui — IMPORTS → holiday_ops.gui.impl (Runtime module namespace reference)
- holiday_ops.gui — IMPORTS → holiday_ops.gui.server_events (Runtime module namespace reference)
- holiday_ops.gui — IMPORTS → holiday_ops.gui.shared (Runtime module namespace reference)
- holiday_ops.gui — IMPORTS → holiday_ops.gui.shop (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:51:35Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 9 relationships.
