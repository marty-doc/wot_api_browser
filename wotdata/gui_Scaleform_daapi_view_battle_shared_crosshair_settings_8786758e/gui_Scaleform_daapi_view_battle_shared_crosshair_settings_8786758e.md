# gui.Scaleform.daapi.view.battle.shared.crosshair.settings runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.crosshair.settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:51Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.crosshair.settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CROSSHAIR_CONTAINER_SWF", 
    "CROSSHAIR_INIT_CALLBACK", 
    "CROSSHAIR_ITEM_PATH_FORMAT", 
    "CROSSHAIR_RADIUS_MC_NAME", 
    "CROSSHAIR_ROOT_PATH", 
    "ROOT_SWF_CONSTANTS", 
    "SHOT_RESULT_TO_ALT_COLOR", 
    "SHOT_RESULT_TO_DEFAULT_COLOR", 
    "SPG_GUN_MARKER_ELEMENTS_COUNT", 
    "absolute_import", 
    "aih_constants"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.settings.CROSSHAIR_CONTAINER_SWF

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.settings.CROSSHAIR_INIT_CALLBACK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.settings.CROSSHAIR_ITEM_PATH_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.settings.CROSSHAIR_RADIUS_MC_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.settings.CROSSHAIR_ROOT_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.settings.ROOT_SWF_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BATTLE_CROSSHAIRS_REGISTER_CALLBACK", 
    "BATTLE_VEHICLE_MARKERS_REGISTER_CALLBACK", 
    "WAITING_TRANSITION_CALLBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.settings.SPG_GUN_MARKER_ELEMENTS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.battle.shared.crosshair.settings.ROOT_SWF_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.settings — IMPORTS → aih_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:51Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 2 relationships.
