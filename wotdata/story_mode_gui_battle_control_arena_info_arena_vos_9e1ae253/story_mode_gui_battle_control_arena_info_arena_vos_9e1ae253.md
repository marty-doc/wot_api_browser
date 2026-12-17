# story_mode.gui.battle_control.arena_info.arena_vos runtime API

- Module: story_mode.gui.battle_control.arena_info.arena_vos
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:57Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### story_mode.gui.battle_control.arena_info.arena_vos

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "VEHICLE_BUNKER_TURRET_TAG", 
    "absolute_import", 
    "getDisplayedClassTag", 
    "typing"
  ]
}

### story_mode.gui.battle_control.arena_info.arena_vos.VEHICLE_BUNKER_TURRET_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.arena_info.arena_vos.getDisplayedClassTag

- Kind: function
- Signature: (vehicleType, defaultClassTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleType", 
      "defaultClassTag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 11, 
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

- story_mode.gui.battle_control.arena_info.arena_vos — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:57Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 1 relationships.
