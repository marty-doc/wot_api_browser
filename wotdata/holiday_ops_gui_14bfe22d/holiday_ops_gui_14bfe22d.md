# holiday_ops.gui runtime API

- Module: holiday_ops.gui
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:30Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### holiday_ops.gui

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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
  "callable": true
}

### holiday_ops.gui.registerHolidayOpsTextFormatters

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

- 2026-12-13T12:31:30Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 9 relationships.
