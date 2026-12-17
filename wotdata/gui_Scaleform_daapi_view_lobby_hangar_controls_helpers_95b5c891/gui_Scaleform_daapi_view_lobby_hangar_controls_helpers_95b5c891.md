# gui.Scaleform.daapi.view.lobby.hangar.controls_helpers runtime API

- Module: gui.Scaleform.daapi.view.lobby.hangar.controls_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:31:42Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DefaultHangarControlsHelper", 
    "EasyTankEquipSetupData", 
    "IEasyTankEquipController", 
    "IHangarControlsHelper", 
    "ILimitedUIController", 
    "LUI_RULES", 
    "R", 
    "RandomHangarControlsHelper", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "makeTooltip", 
    "text_styles", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.DefaultHangarControlsHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getEasyTankEquipSetupData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.DefaultHangarControlsHelper.getEasyTankEquipSetupData

- Kind: method
- Signature: (cls, state, needToShowRepairButton, isAvailableForVehicleByLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.DefaultHangarControlsHelper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "state", 
      "needToShowRepairButton", 
      "isAvailableForVehicleByLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/controls_helpers.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

EasyTankEquipSetupData(visible, enabled, tooltip)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "enabled", 
    "tooltip", 
    "visible"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new EasyTankEquipSetupData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new EasyTankEquipSetupData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData.visible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IEasyTankEquipController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "config", 
    "getLoadoutByVehicleID", 
    "onUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IEasyTankEquipController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IEasyTankEquipController"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IEasyTankEquipController.getLoadoutByVehicleID

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IEasyTankEquipController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getEasyTankEquipSetupData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper.getEasyTankEquipSetupData

- Kind: method
- Signature: (cls, state, needToShowRepairButton, isAvailableForVehicleByLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "state", 
      "needToShowRepairButton", 
      "isAvailableForVehicleByLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/controls_helpers.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.completeAllRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4850, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.completeAllRulesByTypes

- Kind: method
- Signature: (self, ruleTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.completeRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.configVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.isInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.isRuleCompleted

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.isUserSettingsMayShow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.startObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleID", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.startObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleIDs", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4861, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.stopObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleID", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.stopObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleIDs", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.version

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.RandomHangarControlsHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_RES_SHORTCUT", 
    "_RandomHangarControlsHelper__easyTankEquipController", 
    "_RandomHangarControlsHelper__limitedUIController", 
    "getEasyTankEquipSetupData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.RandomHangarControlsHelper.getEasyTankEquipSetupData

- Kind: method
- Signature: (cls, state, needToShowRepairButton, isAvailableForVehicleByLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.RandomHangarControlsHelper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "state", 
      "needToShowRepairButton", 
      "isAvailableForVehicleByLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/controls_helpers.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "header", 
      "body", 
      "note", 
      "attention"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 135, 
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

- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.DefaultHangarControlsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.DefaultHangarControlsHelper.getEasyTankEquipSetupData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.DefaultHangarControlsHelper — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData.enabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData.tooltip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData.visible (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.EasyTankEquipSetupData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IEasyTankEquipController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IEasyTankEquipController.getLoadoutByVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IEasyTankEquipController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IEasyTankEquipController.config (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IEasyTankEquipController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper.getEasyTankEquipSetupData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.isInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController.version (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.ILimitedUIController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.RandomHangarControlsHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.RandomHangarControlsHelper.getEasyTankEquipSetupData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.RandomHangarControlsHelper — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.controls_helpers.IHangarControlsHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.controls_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:31:42Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 34 relationships.
