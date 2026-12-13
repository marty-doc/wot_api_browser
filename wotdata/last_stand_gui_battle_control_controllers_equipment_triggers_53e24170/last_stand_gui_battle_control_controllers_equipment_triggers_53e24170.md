# last_stand.gui.battle_control.controllers.equipment_triggers runtime API

- Module: last_stand.gui.battle_control.controllers.equipment_triggers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:58Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### last_stand.gui.battle_control.controllers.equipment_triggers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE_MARKERS_CONSTS", 
    "_EventArtilleryItem", 
    "_OrderItem", 
    "_ReplayEventArtilleryItem", 
    "_ReplayOrderItem", 
    "absolute_import"
  ]
}

### last_stand.gui.battle_control.controllers.equipment_triggers.BATTLE_MARKERS_CONSTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "COLORS", 
    "COLOR_GREEN", 
    "COLOR_RED", 
    "COLOR_YELLOW", 
    "VEHICLE_TYPE_AT_SPG", 
    "VEHICLE_TYPE_HEAVY_AT_SPG", 
    "VEHICLE_TYPE_HEAVY_SPG", 
    "VEHICLE_TYPE_HEAVY_TANK", 
    "VEHICLE_TYPE_LIGHT_TANK", 
    "VEHICLE_TYPE_MEDIUM_AT_SPG", 
    "VEHICLE_TYPE_MEDIUM_SPG", 
    "VEHICLE_TYPE_MEDIUM_TANK", 
    "VEHICLE_TYPE_SPG"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.battle_control.controllers.equipment_triggers._EventArtilleryItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getMarker", 
    "getMarkerColor"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

### last_stand.gui.battle_control.controllers.equipment_triggers._EventArtilleryItem.getMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._EventArtilleryItem"
}

### last_stand.gui.battle_control.controllers.equipment_triggers._EventArtilleryItem.getMarkerColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._EventArtilleryItem"
}

### last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ACTIVATION_COOLDOWN", 
    "_OrderItem__sessionProvider", 
    "_getErrorMsg", 
    "_lastActivationTime", 
    "_needActivateMapCase", 
    "activate", 
    "canActivate", 
    "deactivate", 
    "getAimingControlMode", 
    "update", 
    "updateMapCase"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

### last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem._getErrorMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem"
}

### last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem._needActivateMapCase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem"
}

### last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.activate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem"
}

### last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem"
}

### last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem"
}

### last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem"
}

### last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem"
}

### last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.updateMapCase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem"
}

### last_stand.gui.battle_control.controllers.equipment_triggers._ReplayEventArtilleryItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getMarker", 
    "getMarkerColor"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem"
  ]
}

### last_stand.gui.battle_control.controllers.equipment_triggers._ReplayEventArtilleryItem.getMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._ReplayEventArtilleryItem"
}

### last_stand.gui.battle_control.controllers.equipment_triggers._ReplayEventArtilleryItem.getMarkerColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._ReplayEventArtilleryItem"
}

### last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ReplayOrderItem__sessionProvider", 
    "_needActivateMapCase", 
    "deactivate", 
    "getAimingControlMode", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem"
  ]
}

### last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem._needActivateMapCase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem"
}

### last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem"
}

### last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem.getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem"
}

### last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.battle_control.controllers.equipment_triggers.BATTLE_MARKERS_CONSTS — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_triggers._EventArtilleryItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_triggers._EventArtilleryItem.getMarker (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._EventArtilleryItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_triggers._EventArtilleryItem.getMarkerColor (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._EventArtilleryItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem._getErrorMsg (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem._needActivateMapCase (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.activate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.canActivate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.deactivate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.getAimingControlMode (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.update (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.updateMapCase (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_triggers._ReplayEventArtilleryItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_triggers._ReplayEventArtilleryItem.getMarker (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._ReplayEventArtilleryItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_triggers._ReplayEventArtilleryItem.getMarkerColor (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._ReplayEventArtilleryItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem._needActivateMapCase (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem.deactivate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem.getAimingControlMode (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem.update (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:58Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 21 relationships.
