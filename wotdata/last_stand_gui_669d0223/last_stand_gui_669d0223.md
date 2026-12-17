# last_stand.gui runtime API

- Module: last_stand.gui
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:59:04Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### last_stand.gui

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "GUI_NATIONS_ORDER_INDEX", 
    "VEHICLE_TYPES_ORDER_INDICES", 
    "absolute_import", 
    "battle_control", 
    "battle_hints", 
    "battle_results", 
    "game_control", 
    "hangar_presets", 
    "impl", 
    "ls_account_settings", 
    "ls_gui_constants", 
    "ls_vehicle_role_helper", 
    "prb_control", 
    "register_additional_params", 
    "scaleform", 
    "server_events", 
    "shared", 
    "sounds", 
    "vehicleComparisonKey"
  ]
}

### last_stand.gui.vehicleComparisonKey

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/__init__.py", 
    "first_line": 6, 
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

- last_stand.gui — IMPORTS → last_stand.gui.battle_control (Runtime module namespace reference)
- last_stand.gui — IMPORTS → last_stand.gui.battle_hints (Runtime module namespace reference)
- last_stand.gui — IMPORTS → last_stand.gui.battle_results (Runtime module namespace reference)
- last_stand.gui — IMPORTS → last_stand.gui.game_control (Runtime module namespace reference)
- last_stand.gui — IMPORTS → last_stand.gui.hangar_presets (Runtime module namespace reference)
- last_stand.gui — IMPORTS → last_stand.gui.impl (Runtime module namespace reference)
- last_stand.gui — IMPORTS → last_stand.gui.ls_account_settings (Runtime module namespace reference)
- last_stand.gui — IMPORTS → last_stand.gui.ls_gui_constants (Runtime module namespace reference)
- last_stand.gui — IMPORTS → last_stand.gui.ls_vehicle_role_helper (Runtime module namespace reference)
- last_stand.gui — IMPORTS → last_stand.gui.prb_control (Runtime module namespace reference)
- last_stand.gui — IMPORTS → last_stand.gui.register_additional_params (Runtime module namespace reference)
- last_stand.gui — IMPORTS → last_stand.gui.scaleform (Runtime module namespace reference)
- last_stand.gui — IMPORTS → last_stand.gui.server_events (Runtime module namespace reference)
- last_stand.gui — IMPORTS → last_stand.gui.shared (Runtime module namespace reference)
- last_stand.gui — IMPORTS → last_stand.gui.sounds (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:59:04Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 15 relationships.
