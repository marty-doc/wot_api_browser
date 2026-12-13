# gui.battle_control.controllers.vse_hud_settings_ctrl.settings.minimap runtime API

- Module: gui.battle_control.controllers.vse_hud_settings_ctrl.settings.minimap
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:16Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.minimap

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BaseClientModel", 
    "MinimapClientModel", 
    "absolute_import"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.minimap.BaseClientModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.minimap.MinimapClientModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "animationDurationPerMeter", 
    "canToggleFullMap", 
    "maximumAnimationDuration", 
    "minimumAnimationDistance", 
    "minimumAnimationDuration", 
    "showGrid"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.minimap.BaseClientModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.minimap.MinimapClientModel — INHERITS → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:16Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
