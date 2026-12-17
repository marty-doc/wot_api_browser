# last_stand.gui.prb_control.entities.pre_queue.entity runtime API

- Module: last_stand.gui.prb_control.entities.pre_queue.entity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:26Z
- Symbols: 125
- Resources: 0

## Runtime symbols

### last_stand.gui.prb_control.entities.pre_queue.entity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "BigWorld", 
    "DifficultyLevel", 
    "FUNCTIONAL_FLAG", 
    "IDifficultyLevelController", 
    "ILSController", 
    "ILSVehicleSelectionController", 
    "LOG_DEBUG", 
    "LastStandActionsValidator", 
    "LastStandBattleScheduler", 
    "LastStandEntity", 
    "LastStandEntryPoint", 
    "LastStandQueueCtx", 
    "PREBATTLE_ACTION_NAME", 
    "PreQueueEntity", 
    "PreQueueEntryPoint", 
    "PreQueueSubscriber", 
    "QUEUE_TYPE", 
    "RECENT_PRB_STORAGE", 
    "SelectResult", 
    "VehiclesWatcher", 
    "absolute_import", 
    "canSelectPrbEntity", 
    "dependency", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "getFirstNewStatusUnlockLevel", 
    "showHangar", 
    "storage_getter", 
    "vehicleAbilitiesCheck"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.entity.DifficultyLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EASY", 
    "HARD", 
    "MEDIUM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController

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

### last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController.getCurrentQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController.getLastSelectedLevel

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController.getLevelInfo

- Kind: method
- Signature: (self, levelNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController.getLevelsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController.getSelectedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController.selectLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController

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

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController"
}

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSController", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "activate", 
    "deactivate", 
    "selectModeVehicle", 
    "selectVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_vehicle_selection_controller.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_vehicle_selection_controller.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController.selectModeVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_vehicle_selection_controller.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController.selectVehicle

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_vehicle_selection_controller.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandActionsValidator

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

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandActionsValidator", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_LastStandBattleScheduler__onEventDisabled", 
    "_LastStandBattleScheduler__onSettingsUpdate", 
    "_doLeave", 
    "_showRandomHangar", 
    "fini", 
    "init", 
    "lsCtrl"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler._LastStandBattleScheduler__onEventDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/scheduler.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler._LastStandBattleScheduler__onSettingsUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/scheduler.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler._doLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/scheduler.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler._showRandomHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/scheduler.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/scheduler.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/scheduler.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_LastStandEntity__difficultyLevelCtrl", 
    "_accountComponent", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToHangar", 
    "_goToQueueUI", 
    "_makeQueueCtxByAction", 
    "_updateEntityType", 
    "_updateVehiclesWatcher", 
    "currentQueueType", 
    "doSelectAction", 
    "fini", 
    "init", 
    "lsCtrl", 
    "lsVehicleCtrl", 
    "queue", 
    "storage"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._accountComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity"
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._createScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._goToHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._updateEntityType

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._updateVehiclesWatcher

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity.currentQueueType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity"
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity.queue

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_LastStandEntryPoint__difficultyLevelCtrl"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandQueueCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getVehicleInventoryID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.QueueCtx"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.entity.LastStandQueueCtx.getVehicleInventoryID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.LastStandQueueCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/ctx.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_QUEUE_TIMEOUT_MSG_KEY", 
    "_createActionsValidator", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_isNeedToShowSystemMessage", 
    "_makeQueueCtxByAction", 
    "_validateParentControl", 
    "dequeue", 
    "doAction", 
    "exitFromQueue", 
    "fini", 
    "getConfirmDialogMeta", 
    "getEntityType", 
    "getPermissions", 
    "getQueueType", 
    "getRequestCtx", 
    "hasLockedState", 
    "init", 
    "isInQueue", 
    "leave", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "queue", 
    "request", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity", 
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._validateParentControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.dequeue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.exitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pID"
    ], 
    "code_flags": 75, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getRequestCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onArenaJoinFailure

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueueError

- Kind: method
- Signature: (self, queueType, errorCode, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "queueType", 
      "errorCode"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromArena

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromQueue

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.queue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_goToEntity", 
    "create", 
    "join", 
    "makeDefCtx", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint._goToEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.subscribe

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.unsubscribe

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/entity.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.QUEUE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.entity.RECENT_PRB_STORAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SelectResult(isProcessed, newEntry)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isProcessed", 
    "newEntry"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SelectResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SelectResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult", 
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

### last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult.isProcessed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

### last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult.newEntry

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

### last_stand.gui.prb_control.entities.pre_queue.entity.VehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getUnsuitableVehicles", 
    "itemsCache", 
    "lsCtrl"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

### last_stand.gui.prb_control.entities.pre_queue.entity.VehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.pre_queue.entity.VehiclesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onClear"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/vehicles_watcher.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.canSelectPrbEntity

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.g_currentVehicle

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

### last_stand.gui.prb_control.entities.pre_queue.entity.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

### last_stand.gui.prb_control.entities.pre_queue.entity.getFirstNewStatusUnlockLevel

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
    "filename": "last_stand/scripts/client/last_stand/gui/ls_account_settings.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.showHangar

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
    "filename": "last_stand/scripts/client/last_stand/gui/shared/event_dispatcher.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.pre_queue.entity.storage_getter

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

### last_stand.gui.prb_control.entities.pre_queue.entity.vehicleAbilitiesCheck

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/__init__.py", 
    "first_line": 6, 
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

- last_stand.gui.prb_control.entities.pre_queue.entity.DifficultyLevel — INHERITS → enum.IntEnum (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG — INHERITS → gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController.getCurrentQueueType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController.getLastSelectedLevel (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController.getLevelInfo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController.getLevelsInfo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController.getSelectedLevel (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController.selectLevel (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.IDifficultyLevelController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.pre_queue.entity.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController.activate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController.deactivate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController.selectModeVehicle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController.selectVehicle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.ILSVehicleSelectionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandActionsValidator — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.LastStandActionsValidator._createVehiclesValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandActionsValidator — INHERITS → gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler._LastStandBattleScheduler__onEventDisabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler._LastStandBattleScheduler__onSettingsUpdate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler._doLeave (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler._showRandomHangar (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler.fini (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler.init (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandBattleScheduler — INHERITS → gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._createActionsValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._createScheduler (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._doDequeue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._doQueue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._exitFromQueueUI (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._goToHangar (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._goToQueueUI (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._makeQueueCtxByAction (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._updateEntityType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._updateVehiclesWatcher (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity.doSelectAction (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity.fini (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity.init (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity.queue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity._accountComponent (Runtime property descriptor)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity.currentQueueType (Runtime property descriptor)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandEntryPoint — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandQueueCtx — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.LastStandQueueCtx.getVehicleInventoryID (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.LastStandQueueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._createActionsValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doDequeue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doQueue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._exitFromQueueUI (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._goToQueueUI (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._validateParentControl (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.dequeue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.doAction (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.exitFromQueue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.fini (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getEntityType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getPermissions (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getQueueType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getRequestCtx (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.hasLockedState (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.init (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.isInQueue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.leave (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onArenaJoinFailure (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onDequeued (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueueError (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueued (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromArena (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromQueue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.queue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.request (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.showGUI (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — INHERITS → gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint._goToEntity (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.create (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.join (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.makeDefCtx (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.select (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — INHERITS → gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.subscribe (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.unsubscribe (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.QUEUE_TYPE — INHERITS → constants.QUEUE_TYPE (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.QUEUE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult._asdict (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult._make (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult._replace (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult.isProcessed (Runtime property descriptor)
- last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult.newEntry (Runtime property descriptor)
- last_stand.gui.prb_control.entities.pre_queue.entity.SelectResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.VehiclesWatcher — DECLARES_METHOD → last_stand.gui.prb_control.entities.pre_queue.entity.VehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- last_stand.gui.prb_control.entities.pre_queue.entity.VehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity.storage_getter — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.prb_control.entities.pre_queue.entity — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- last_stand.gui.prb_control.entities.pre_queue.entity — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- last_stand.gui.prb_control.entities.pre_queue.entity — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.gui.prb_control.entities.pre_queue.entity — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:26Z | runtime_introspection | Read-only REPL inventory: 125 symbols and 124 relationships.
