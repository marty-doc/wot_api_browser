# gui.battle_control.controllers.consumables runtime API

- Module: gui.battle_control.controllers.consumables
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:04Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.consumables

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_EQUIPMENT_CONTROLLERS", 
    "_REPLAY_EQUIPMENT_CONTROLLERS", 
    "absolute_import", 
    "ammo_ctrl", 
    "createAmmoCtrl", 
    "createEquipmentCtrl", 
    "createOptDevicesCtrl", 
    "equipment_ctrl", 
    "extendEquipmentController", 
    "opt_device_in_battle", 
    "opt_device_sound_ctrl", 
    "opt_devices_ctrl"
  ]
}

### gui.battle_control.controllers.consumables.createAmmoCtrl

- Kind: function
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.consumables.createEquipmentCtrl

- Kind: function
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.consumables.createOptDevicesCtrl

- Kind: function
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.consumables.extendEquipmentController

- Kind: function
- Signature: (equipmentItems, replayEquipmentItems)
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

- gui.battle_control.controllers.consumables — IMPORTS → gui.battle_control.controllers.consumables.ammo_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.consumables — IMPORTS → gui.battle_control.controllers.consumables.equipment_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.consumables — IMPORTS → gui.battle_control.controllers.consumables.opt_device_in_battle (Runtime module namespace reference)
- gui.battle_control.controllers.consumables — IMPORTS → gui.battle_control.controllers.consumables.opt_device_sound_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.consumables — IMPORTS → gui.battle_control.controllers.consumables.opt_devices_ctrl (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:04Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 5 relationships.
