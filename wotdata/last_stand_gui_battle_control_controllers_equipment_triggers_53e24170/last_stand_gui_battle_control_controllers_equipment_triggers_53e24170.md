# last_stand.gui.battle_control.controllers.equipment_triggers runtime API

- Module: last_stand.gui.battle_control.controllers.equipment_triggers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:59:13Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### last_stand.gui.battle_control.controllers.equipment_triggers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "attribute_count": 13, 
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
  "attribute_count": 2, 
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
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._EventArtilleryItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_triggers.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_triggers._EventArtilleryItem.getMarkerColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._EventArtilleryItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_triggers.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem._needActivateMapCase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.activate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem.updateMapCase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._OrderItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stage"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_triggers._ReplayEventArtilleryItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._ReplayEventArtilleryItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_triggers.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_triggers._ReplayEventArtilleryItem.getMarkerColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._ReplayEventArtilleryItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_triggers.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1836, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1814, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem.getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_triggers._ReplayOrderItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1823, 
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

- 2026-12-17T12:59:13Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 21 relationships.
