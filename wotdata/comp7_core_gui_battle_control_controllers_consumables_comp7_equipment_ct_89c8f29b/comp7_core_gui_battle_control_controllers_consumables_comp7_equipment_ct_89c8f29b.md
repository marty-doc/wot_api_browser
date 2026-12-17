# comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl runtime API

- Module: comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:27Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "Comp7EquipmentController", 
    "Comp7ReplayEquipmentController", 
    "EQUIPMENT_STAGES", 
    "EQUIPMENT_TAG_TO_ITEM", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "PoiEquipmentNamesByPoiType", 
    "PoiStateUpdateSystem", 
    "REPLAY_EQUIPMENT_TAG_TO_ITEM", 
    "absolute_import", 
    "avatar_getter", 
    "equipment_ctrl", 
    "events", 
    "g_eventBus", 
    "typing", 
    "vehicles", 
    "viewvalues"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_Comp7EquipmentController__addPoiByType", 
    "_Comp7EquipmentController__getPoiEquipment", 
    "_Comp7EquipmentController__onPoiAdded", 
    "_Comp7EquipmentController__onRoleEquipmentCounterChanged", 
    "_Comp7EquipmentController__onRoleEquipmentStateChanged", 
    "_Comp7EquipmentController__rediscoverPoi", 
    "_Comp7EquipmentController__rediscoverRoleSkill", 
    "clear", 
    "createItem", 
    "getRoleEquipmentCounter", 
    "getRoleEquipmentPreviousState", 
    "getRoleEquipmentState", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__addPoiByType

- Kind: method
- Signature: (self, poiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/consumables/comp7_equipment_ctrl.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__getPoiEquipment

- Kind: method
- Signature: (poiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "poiType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/consumables/comp7_equipment_ctrl.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__onPoiAdded

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/consumables/comp7_equipment_ctrl.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__onRoleEquipmentCounterChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/consumables/comp7_equipment_ctrl.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__onRoleEquipmentStateChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/consumables/comp7_equipment_ctrl.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__rediscoverPoi

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/consumables/comp7_equipment_ctrl.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__rediscoverRoleSkill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/consumables/comp7_equipment_ctrl.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leave"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/consumables/comp7_equipment_ctrl.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.createItem

- Kind: method
- Signature: (cls, descriptor, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "cls", 
      "descriptor", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/consumables/comp7_equipment_ctrl.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.getRoleEquipmentCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/consumables/comp7_equipment_ctrl.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.getRoleEquipmentPreviousState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/consumables/comp7_equipment_ctrl.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.getRoleEquipmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/consumables/comp7_equipment_ctrl.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/consumables/comp7_equipment_ctrl.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/consumables/comp7_equipment_ctrl.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7ReplayEquipmentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "createItem"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer", 
    "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7ReplayEquipmentController.createItem

- Kind: method
- Signature: (cls, descriptor, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7ReplayEquipmentController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "cls", 
      "descriptor", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/consumables/comp7_equipment_ctrl.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.EQUIPMENT_STAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.EQUIPMENT_STAGES.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.EQUIPMENT_STAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2057, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ListenersIterate", 
    "Reactions", 
    "StateAccess", 
    "StateIterate", 
    "getStateAccess", 
    "getStates", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem.getStateAccess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem.getStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/managers.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__addPoiByType (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__getPoiEquipment (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__onPoiAdded (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__onRoleEquipmentCounterChanged (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__onRoleEquipmentStateChanged (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__rediscoverPoi (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__rediscoverRoleSkill (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.clear (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.createItem (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.getRoleEquipmentCounter (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.getRoleEquipmentPreviousState (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.getRoleEquipmentState (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.startControl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.stopControl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7ReplayEquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7ReplayEquipmentController.createItem (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7ReplayEquipmentController — INHERITS → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7ReplayEquipmentController — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.EQUIPMENT_STAGES — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem.getStateAccess (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem.getStates (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem.periodUpdate (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem — INHERITS → CGF.System (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl — IMPORTS → CGF (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl — IMPORTS → Event (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl — IMPORTS → gui.battle_control.controllers.consumables.equipment_ctrl (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl — IMPORTS → gui.shared.events (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl — IMPORTS → items.vehicles (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:27Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 32 relationships.
