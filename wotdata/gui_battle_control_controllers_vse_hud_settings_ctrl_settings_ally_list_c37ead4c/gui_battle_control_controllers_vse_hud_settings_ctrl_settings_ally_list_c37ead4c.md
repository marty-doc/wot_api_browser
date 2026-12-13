# gui.battle_control.controllers.vse_hud_settings_ctrl.settings.ally_list runtime API

- Module: gui.battle_control.controllers.vse_hud_settings_ctrl.settings.ally_list
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:25Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.ally_list

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AllyListClientModel", 
    "BaseClientModel", 
    "absolute_import"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.ally_list.AllyListClientModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "highlightElite", 
    "showFrags", 
    "showVehicleTypeIcon"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.ally_list.BaseClientModel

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.ally_list.AllyListClientModel — INHERITS → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.ally_list.BaseClientModel — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:15Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
