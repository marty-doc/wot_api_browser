# gui.impl.lobby.easy_tank_equip.easy_tank_equip_vehicle runtime API

- Module: gui.impl.lobby.easy_tank_equip.easy_tank_equip_vehicle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:59Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_vehicle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EasyTankEquipCopyVehicle", 
    "g_easyTankEquipCopyVehicle"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_vehicle._EasyTankEquipCopyVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_EasyTankEquipCopyVehicle__vehicle", 
    "clear", 
    "isPresent", 
    "item", 
    "setVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_vehicle._EasyTankEquipCopyVehicle.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_vehicle._EasyTankEquipCopyVehicle"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_vehicle._EasyTankEquipCopyVehicle.isPresent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_vehicle._EasyTankEquipCopyVehicle"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_vehicle._EasyTankEquipCopyVehicle.item

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_vehicle._EasyTankEquipCopyVehicle"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_vehicle._EasyTankEquipCopyVehicle.setVehicle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_vehicle._EasyTankEquipCopyVehicle"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.easy_tank_equip.easy_tank_equip_vehicle._EasyTankEquipCopyVehicle — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_vehicle._EasyTankEquipCopyVehicle.clear (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_vehicle._EasyTankEquipCopyVehicle — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_vehicle._EasyTankEquipCopyVehicle.isPresent (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_vehicle._EasyTankEquipCopyVehicle — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.easy_tank_equip_vehicle._EasyTankEquipCopyVehicle.setVehicle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_vehicle._EasyTankEquipCopyVehicle — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.easy_tank_equip_vehicle._EasyTankEquipCopyVehicle.item (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_vehicle._EasyTankEquipCopyVehicle — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:58:45Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
