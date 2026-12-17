# gui.battle_control.controllers.vse_hud_settings_ctrl.settings.battle_communication runtime API

- Module: gui.battle_control.controllers.vse_hud_settings_ctrl.settings.battle_communication
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:43Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.battle_communication

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BaseClientModel", 
    "BattleCommunicationModel", 
    "absolute_import"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.battle_communication.BaseClientModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.battle_communication.BattleCommunicationModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "hide"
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

- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.battle_communication.BaseClientModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.battle_communication.BattleCommunicationModel — INHERITS → gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:43Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
