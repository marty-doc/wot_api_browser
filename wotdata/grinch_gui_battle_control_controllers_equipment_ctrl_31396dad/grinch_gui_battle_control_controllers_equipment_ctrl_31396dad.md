# grinch.gui.battle_control.controllers.equipment_ctrl runtime API

- Module: grinch.gui.battle_control.controllers.equipment_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:05Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### grinch.gui.battle_control.controllers.equipment_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BigWorld", 
    "EQUIPMENT_STAGES", 
    "EquipmentsReplayPlayer", 
    "GrinchAbilities", 
    "GrinchEquipmentsController", 
    "GrinchReplayEquipmentsController", 
    "Math", 
    "Optional", 
    "TYPE_CHECKING", 
    "Tuple", 
    "_ActivationError", 
    "_GrinchAimingVisualScriptItem", 
    "_GrinchCameraDirectionAimingVisualScriptItem", 
    "_GrinchReplayItem", 
    "_GrinchVisualScriptItem", 
    "_ReplayItem", 
    "_VisualScriptItem", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "equipment_ctrl", 
    "forEach", 
    "getShotTargetInfo", 
    "logging", 
    "registerController", 
    "registerEquipmentItem", 
    "registerEquipmentsItems"
  ]
}

### grinch.gui.battle_control.controllers.equipment_ctrl.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_BONUS_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.battle_control.controllers.equipment_ctrl.EQUIPMENT_STAGES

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

### grinch.gui.battle_control.controllers.equipment_ctrl.EQUIPMENT_STAGES.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.EQUIPMENT_STAGES", 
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

### grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_EquipmentsReplayPlayer__callbackID", 
    "_EquipmentsReplayPlayer__callbackTimeID", 
    "_EquipmentsReplayPlayer__percentGetters", 
    "_EquipmentsReplayPlayer__percents", 
    "_EquipmentsReplayPlayer__tick", 
    "_EquipmentsReplayPlayer__tickInSeconds", 
    "_EquipmentsReplayPlayer__timeGetters", 
    "_EquipmentsReplayPlayer__timeLoop", 
    "_EquipmentsReplayPlayer__timeLoopInSeconds", 
    "_EquipmentsReplayPlayer__times", 
    "canActivate", 
    "changeSetting", 
    "changeSettingByTag", 
    "clear", 
    "createItem", 
    "getActivationCode", 
    "setEquipment"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
  ]
}

### grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__tickInSeconds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__timeLoop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__timeLoopInSeconds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.changeSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "intCD", 
      "entityName", 
      "avatar", 
      "idx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.changeSettingByTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tag", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leave"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.createItem

- Kind: method
- Signature: (cls, descriptor, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer", 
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
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.getActivationCode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.setEquipment

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl.GrinchAbilities

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "GRINCH_BLIZZARD", 
    "GRINCH_DART", 
    "GRINCH_HEAL", 
    "GRINCH_JUMP", 
    "GRINCH_MISSILES", 
    "GRINCH_RAGE", 
    "GRINCH_RAM", 
    "GRINCH_REPAIR_KIT", 
    "GRINCH_SONAR", 
    "GRINCH_STEALTH", 
    "GRINCH_TURRET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.battle_control.controllers.equipment_ctrl.GrinchEquipmentsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_doChangeSetting"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
  ]
}

### grinch.gui.battle_control.controllers.equipment_ctrl.GrinchEquipmentsController._doChangeSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.GrinchEquipmentsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/controllers/equipment_ctrl.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl.GrinchReplayEquipmentsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer", 
    "grinch.gui.battle_control.controllers.equipment_ctrl.GrinchEquipmentsController"
  ]
}

### grinch.gui.battle_control.controllers.equipment_ctrl.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### grinch.gui.battle_control.controllers.equipment_ctrl.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ActivationError(key, ctx)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "key"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError", 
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

### grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ActivationError object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError", 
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

### grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ActivationError object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError", 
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

### grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError"
}

### grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError"
}

### grinch.gui.battle_control.controllers.equipment_ctrl._GrinchAimingVisualScriptItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getAimingControlMode", 
    "setLocked"
  ], 
  "bases": [
    "grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem"
  ]
}

### grinch.gui.battle_control.controllers.equipment_ctrl._GrinchAimingVisualScriptItem._getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._GrinchAimingVisualScriptItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/controllers/equipment_ctrl.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl._GrinchAimingVisualScriptItem.setLocked

- Kind: method
- Signature: (self, isLocked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._GrinchAimingVisualScriptItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLocked"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/controllers/equipment_ctrl.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl._GrinchCameraDirectionAimingVisualScriptItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "activate"
  ], 
  "bases": [
    "grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem"
  ]
}

### grinch.gui.battle_control.controllers.equipment_ctrl._GrinchCameraDirectionAimingVisualScriptItem.activate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._GrinchCameraDirectionAimingVisualScriptItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/controllers/equipment_ctrl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl._GrinchReplayItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem"
  ]
}

### grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_animationType", 
    "_descriptor", 
    "_index", 
    "_isLocked", 
    "_prevQuantity", 
    "_prevStage", 
    "_quantity", 
    "_serverPrevStage", 
    "_stage", 
    "_tags", 
    "_timeRemaining", 
    "_totalTime", 
    "canActivate", 
    "getQuantity", 
    "getTimeRemaining", 
    "getTotalTime", 
    "isLocked", 
    "setLocked"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem"
  ]
}

### grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/controllers/equipment_ctrl.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem.getQuantity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/controllers/equipment_ctrl.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem.getTimeRemaining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/controllers/equipment_ctrl.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem.getTotalTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/controllers/equipment_ctrl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem.isLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/controllers/equipment_ctrl.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem.setLocked

- Kind: method
- Signature: (self, isLocked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLocked"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/controllers/equipment_ctrl.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ReplayItem__cooldownTime", 
    "canActivate", 
    "getCooldownPercents", 
    "getEntitiesIterator", 
    "getReplayTimeRemaining", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
  ]
}

### grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem", 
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
    "first_line": 1776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem.getCooldownPercents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem.getReplayTimeRemaining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem", 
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
    "first_line": 1768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_getAimingControlMode", 
    "_getComponent", 
    "_getErrorMsg", 
    "canActivate", 
    "canDeactivate", 
    "deactivate", 
    "getAnimationType", 
    "getEntitiesIterator", 
    "update", 
    "updateMapCase"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

### grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem._getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem._getComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem._getErrorMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1069, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem", 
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
    "first_line": 1076, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.canDeactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.getAnimationType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem", 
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
    "first_line": 1126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.updateMapCase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem", 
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
    "first_line": 1105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### grinch.gui.battle_control.controllers.equipment_ctrl.forEach

- Kind: function
- Signature: (function, sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "function", 
      "sequence"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl.getShotTargetInfo

- Kind: function
- Signature: (vehicle, preferredTargetPoint, gunRotator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicle", 
      "preferredTargetPoint", 
      "gunRotator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/AimingSystems/__init__.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl.registerController

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/controllers/equipment_ctrl.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl.registerEquipmentItem

- Kind: function
- Signature: (equipmentName, itemCls, replayItemCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "equipmentName", 
      "itemCls", 
      "replayItemCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_control.controllers.equipment_ctrl.registerEquipmentsItems

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/controllers/equipment_ctrl.py", 
    "first_line": 141, 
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

- grinch.gui.battle_control.controllers.equipment_ctrl.ARENA_BONUS_TYPE — INHERITS → constants.ARENA_BONUS_TYPE (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl.ARENA_BONUS_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl.EQUIPMENT_STAGES — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__tick (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__tickInSeconds (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__timeLoop (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__timeLoopInSeconds (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.canActivate (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.changeSetting (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.changeSettingByTag (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.clear (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.createItem (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.getActivationCode (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.setEquipment (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl.GrinchAbilities — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl.GrinchEquipmentsController — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl.GrinchEquipmentsController._doChangeSetting (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl.GrinchEquipmentsController — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl.GrinchReplayEquipmentsController — INHERITS → grinch.gui.battle_control.controllers.equipment_ctrl.GrinchEquipmentsController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl.GrinchReplayEquipmentsController — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError._asdict (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError._make (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError._replace (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError — DECLARES_PROPERTY → grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError.ctx (Runtime property descriptor)
- grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError — DECLARES_PROPERTY → grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError.key (Runtime property descriptor)
- grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError — INHERITS → __builtin__.tuple (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl._GrinchAimingVisualScriptItem — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._GrinchAimingVisualScriptItem._getAimingControlMode (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._GrinchAimingVisualScriptItem — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._GrinchAimingVisualScriptItem.setLocked (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._GrinchAimingVisualScriptItem — INHERITS → grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl._GrinchCameraDirectionAimingVisualScriptItem — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._GrinchCameraDirectionAimingVisualScriptItem.activate (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._GrinchCameraDirectionAimingVisualScriptItem — INHERITS → grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl._GrinchReplayItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem.canActivate (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem.getQuantity (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem.getTimeRemaining (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem.getTotalTime (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem.isLocked (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem.setLocked (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem.canActivate (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem.getCooldownPercents (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem.getEntitiesIterator (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem.getReplayTimeRemaining (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem.update (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem._getAimingControlMode (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem._getComponent (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem._getErrorMsg (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.canActivate (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.canDeactivate (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.deactivate (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.getAnimationType (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.getEntitiesIterator (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.update (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem — DECLARES_METHOD → grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.updateMapCase (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch.gui.battle_control.controllers.equipment_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.equipment_ctrl — IMPORTS → Math (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.equipment_ctrl — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.equipment_ctrl — IMPORTS → gui.battle_control.controllers.consumables.equipment_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.equipment_ctrl — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:05Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 63 relationships.
