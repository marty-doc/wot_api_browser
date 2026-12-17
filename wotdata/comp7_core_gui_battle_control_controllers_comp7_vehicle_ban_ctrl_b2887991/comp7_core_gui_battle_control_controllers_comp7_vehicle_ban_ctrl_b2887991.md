# comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl runtime API

- Module: comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:26Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ArenaPrebattlePhase", 
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "Comp7VehicleBanController", 
    "Event", 
    "EventManager", 
    "IBattleController", 
    "absolute_import"
  ]
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.ArenaPrebattlePhase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "NONE", 
    "PICK", 
    "PREPICK", 
    "VOTING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Comp7VehicleBanController__updatePhase", 
    "bannedVehicles", 
    "candidatesForBan", 
    "chooseVehicleForBan", 
    "confirmBanVehicle", 
    "getArenaPrebattlePhase", 
    "getControllerID", 
    "getPlayerChoiceForBan", 
    "getVehicleCopies", 
    "isVehicleBanEnabled", 
    "startControl", 
    "stopControl", 
    "updatePlayersChoiceForBan", 
    "updateVehicleCopiesInfo", 
    "vehicleBanEndTime", 
    "vehiclePrepickEndTime", 
    "vehiclesListForBan"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController._Comp7VehicleBanController__updatePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_vehicle_ban_ctrl.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.bannedVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController"
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.candidatesForBan

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController"
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.chooseVehicleForBan

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_vehicle_ban_ctrl.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.confirmBanVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_vehicle_ban_ctrl.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.getArenaPrebattlePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_vehicle_ban_ctrl.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_vehicle_ban_ctrl.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.getPlayerChoiceForBan

- Kind: method
- Signature: (self, playerDatabaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerDatabaseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_vehicle_ban_ctrl.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.getVehicleCopies

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_vehicle_ban_ctrl.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.isVehicleBanEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController"
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.startControl

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_vehicle_ban_ctrl.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_vehicle_ban_ctrl.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.updatePlayersChoiceForBan

- Kind: method
- Signature: (self, playersChoiceForBan)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playersChoiceForBan"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_vehicle_ban_ctrl.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.updateVehicleCopiesInfo

- Kind: method
- Signature: (self, vehicleCopiesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCopiesInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_vehicle_ban_ctrl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.vehicleBanEndTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController"
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.vehiclePrepickEndTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController"
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.vehiclesListForBan

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController"
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager"
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 9, 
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

- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.ArenaPrebattlePhase — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController._Comp7VehicleBanController__updatePhase (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.chooseVehicleForBan (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.confirmBanVehicle (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.getArenaPrebattlePhase (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.getControllerID (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.getPlayerChoiceForBan (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.getVehicleCopies (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.startControl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.stopControl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.updatePlayersChoiceForBan (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.updateVehicleCopiesInfo (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.bannedVehicles (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.candidatesForBan (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.isVehicleBanEnabled (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.vehicleBanEndTime (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.vehiclePrepickEndTime (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController.vehiclesListForBan (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Comp7VehicleBanController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager.clear (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager.register (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager.hasAnyListener (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Event — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Event.clear (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController.startControl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController.stopControl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl.IBattleController — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_vehicle_ban_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:26Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 32 relationships.
