# last_stand.gui.prb_control.entities.pre_queue.actions_validator runtime API

- Module: last_stand.gui.prb_control.entities.pre_queue.actions_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:25Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### last_stand.gui.prb_control.entities.pre_queue.actions_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BaseActionsValidator", 
    "IDifficultyLevelController", 
    "ILSController", 
    "LastStandActionsValidator", 
    "LastStandStateValidator", 
    "LastStandVehiclesValidator", 
    "PREBATTLE_RESTRICTION", 
    "PRE_QUEUE_RESTRICTION", 
    "PreQueueActionsValidator", 
    "ValidationResult", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_validate", 
    "addValidator", 
    "addWarning", 
    "removeValidator", 
    "removeWarning"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "validator"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "warning"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator

- Kind: method
- Signature: (self, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "validator"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "warning"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_isEnabled", 
    "_validate", 
    "canPlayerDoAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ignoreEnable"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/actions_validator.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getCurrentQueueType", 
    "getLastSelectedLevel", 
    "getLevelInfo", 
    "getLevelsInfo", 
    "getSelectedLevel", 
    "onChangeDifficultyLevel", 
    "onChangeDifficultyLevelStatus", 
    "onLevelsInfoReady", 
    "selectLevel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController.getCurrentQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController.getLastSelectedLevel

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController.getLevelInfo

- Kind: method
- Signature: (self, levelNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "levelNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController.getLevelsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController.getSelectedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController.selectLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController"
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/actions_validator.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandStateValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_validate", 
    "lsCtrl"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandStateValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandStateValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/actions_validator.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandVehiclesValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_LastStandVehiclesValidator__difficultyLevelCtrl", 
    "_validate", 
    "lsCtrl"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandVehiclesValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandVehiclesValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/actions_validator.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "CREW_NOT_FULL", 
    "HAS_PLAYER_IN_BATTLE", 
    "LIMIT_AMMO", 
    "LIMIT_AT_SPG", 
    "LIMIT_CLASSES", 
    "LIMIT_CLASS_LEVEL", 
    "LIMIT_COMPONENTS", 
    "LIMIT_HEAVY_TANK", 
    "LIMIT_LEVEL", 
    "LIMIT_LIGHT_TANK", 
    "LIMIT_MAX_COUNT", 
    "LIMIT_MAX_OBSERVERS", 
    "LIMIT_MEDIUM_TANK", 
    "LIMIT_MIN_COUNT", 
    "LIMIT_NATIONS", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_SHELLS", 
    "LIMIT_SPG", 
    "LIMIT_TAGS", 
    "LIMIT_TOTAL_LEVEL", 
    "LIMIT_VEHICLES", 
    "PREVIEW_VEHICLE_IS_PRESENT", 
    "SERVER_LIMITS", 
    "TEAM_IS_IN_QUEUE", 
    "TUTORIAL_NOT_FINISHED", 
    "UNDEFINED", 
    "UNIT_NOT_FULL", 
    "UNSUITABLE_VEHICLE_FOR_BATTLE_ROYALE", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CLASS_LIMITS", 
    "VEHICLE_EPIC_ONLY", 
    "VEHICLE_GROUP_IS_NOT_READY", 
    "VEHICLE_GROUP_MIN", 
    "VEHICLE_GROUP_REQUIRED", 
    "VEHICLE_IGR_RENTALS_IS_OVER", 
    "VEHICLE_INVALID_STATES", 
    "VEHICLE_IN_BATTLE", 
    "VEHICLE_IN_PREMIUM_IGR_ONLY", 
    "VEHICLE_NOT_PRESENT", 
    "VEHICLE_NOT_READY", 
    "VEHICLE_NOT_SUPPORTED", 
    "VEHICLE_RENTALS_IS_OVER", 
    "VEHICLE_ROAMING", 
    "VEHICLE_ROTATION_GROUP_LOCKED", 
    "VEHICLE_TELECOM_RENTALS_IS_OVER", 
    "VEHICLE_WILL_BE_UNLOCKED", 
    "VEHICLE_WOT_PLUS_EXCLUSIVE_UNAVAILABLE", 
    "getVehClassRestrictions", 
    "getVehClassTags", 
    "inVehClassLimit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassRestrictions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassTags

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION.inVehClassLimit

- Kind: method
- Signature: (cls, search)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "search"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.PRE_QUEUE_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BAN_IS_SET", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_NO_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MODE_IS_IN_PREANNOUNCE", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "MODE_SEASON_ENDED", 
    "QUALIFICATION_RESULTS_PROCESSING", 
    "UNDEFINED", 
    "VEHICLE_LIMITS", 
    "VEHICLE_WILL_BE_UNLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createPreviewVehiclesValidator", 
    "_createStateValidator", 
    "_createTutorialValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/actions_validator.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/actions_validator.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/actions_validator.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/actions_validator.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ValidationResult(isValid, restriction, ctx)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "isValid", 
    "restriction"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult", 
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

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult", 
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

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult", 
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

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

### last_stand.gui.prb_control.entities.pre_queue.actions_validator.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController.getCurrentQueueType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController.getLastSelectedLevel (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController.getLevelInfo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController.getLevelsInfo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController.getSelectedLevel (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController.selectLevel (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.IDifficultyLevelController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandActionsValidator — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandActionsValidator._createVehiclesValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandActionsValidator — INHERITS → gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandStateValidator — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandStateValidator._validate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandStateValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandVehiclesValidator — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandVehiclesValidator._validate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.LastStandVehiclesValidator — INHERITS → gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassRestrictions (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION.getVehClassTags (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION.inVehClassLimit (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.PREBATTLE_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.PRE_QUEUE_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createPreviewVehiclesValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createStateValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createTutorialValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator._createVehiclesValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.PreQueueActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._make (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._replace (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- last_stand.gui.prb_control.entities.pre_queue.actions_validator — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:25Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 64 relationships.
