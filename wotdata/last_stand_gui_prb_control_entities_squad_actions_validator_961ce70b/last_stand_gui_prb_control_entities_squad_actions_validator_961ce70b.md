# last_stand.gui.prb_control.entities.squad.actions_validator runtime API

- Module: last_stand.gui.prb_control.entities.squad.actions_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:29Z
- Symbols: 409
- Resources: 0

## Runtime symbols

### last_stand.gui.prb_control.entities.squad.actions_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "AsyncReturn", 
    "CURRENT_QUEUE_TYPE_KEY", 
    "DEFAULT_UNIT_DIFFICULTY_LEVELS", 
    "ILSController", 
    "IPlatoonController", 
    "LastStandSquadActionsHandler", 
    "LastStandSquadActionsValidator", 
    "LastStandSquadSettingsCtx", 
    "LastStandStateValidator", 
    "SquadActionsHandler", 
    "SquadActionsValidator", 
    "SquadVehiclesValidator", 
    "UNIT_DIFFICULTY_LEVELS_KEY", 
    "UNIT_LS_EXTRA_DATA_KEY", 
    "UNIT_RESTRICTION", 
    "ValidationResult", 
    "Vehicle", 
    "absolute_import", 
    "await_callback", 
    "checkVehicleAbilitiesFull", 
    "dependency", 
    "findFirst", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "showBattleResult", 
    "wg_async"
  ]
}

### last_stand.gui.prb_control.entities.squad.actions_validator.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### last_stand.gui.prb_control.entities.squad.actions_validator.CURRENT_QUEUE_TYPE_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController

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

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController", 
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

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController", 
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

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController", 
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

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController", 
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

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController", 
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

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController", 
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

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController", 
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

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController", 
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

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController", 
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

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController", 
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

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController", 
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

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController", 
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

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController", 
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

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController", 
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

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController", 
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

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController", 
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

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController", 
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

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController", 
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

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController", 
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

### last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ILSController", 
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

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startAutoSearchOnUnitJoin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hideOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toggleUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isExit", 
      "ignoreConfirmation", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slots"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "mapID", 
      "entity", 
      "currentVehicle", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "platoonTank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xPopoverOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skipAmmocheck", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_checkVehicleAmmo", 
    "_isSquadHavePlayersInBattle", 
    "_loadWindow", 
    "_updateSquadCtx", 
    "setUnitChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
  ]
}

### last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler._checkVehicleAmmo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler._isSquadHavePlayersInBattle

- Kind: method
- Signature: (slotPlayer, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "slotPlayer", 
      "playerInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler._loadWindow

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler._updateSquadCtx

- Kind: method
- Signature: (self, initCtx, squadCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "initCtx", 
      "squadCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler.setUnitChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadHangar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator"
  ]
}

### last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadSettingsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_arenaUniqueID", 
    "getArenaUniqueID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx"
  ]
}

### last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadSettingsCtx.getArenaUniqueID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadSettingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/ctx.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.LastStandStateValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_LastStandStateValidator__platoonCtrl", 
    "_validate", 
    "lsCtrl"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator"
  ]
}

### last_stand.gui.prb_control.entities.squad.actions_validator.LastStandStateValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.LastStandStateValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_checkVehicleAmmo", 
    "_getTeamReady", 
    "_goToQueueUI", 
    "_isSquadHavePlayersInBattle", 
    "_loadWindow", 
    "_onKickedFromQueue", 
    "_setCreatorReady", 
    "_showInviteSentMessage", 
    "_updateSquadCtx", 
    "_validateUnitState", 
    "clear", 
    "execute", 
    "executeFini", 
    "executeInit", 
    "exitFromQueue", 
    "processInvites", 
    "setPlayerInfoChanged", 
    "setPlayersChanged", 
    "setUnitChanged", 
    "usersStorage"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
  ]
}

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._checkVehicleAmmo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._getTeamReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._isSquadHavePlayersInBattle

- Kind: method
- Signature: (slotPlayer, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "slotPlayer", 
      "playerInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._loadWindow

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._onKickedFromQueue

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._setCreatorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._showInviteSentMessage

- Kind: method
- Signature: (self, accountsToInvite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountsToInvite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._updateSquadCtx

- Kind: method
- Signature: (self, initCtx, squadCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "initCtx", 
      "squadCtx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._validateUnitState

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.execute

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.executeFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.executeInit

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.exitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.processInvites

- Kind: method
- Signature: (self, accountsToInvite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountsToInvite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.setPlayerInfoChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.setPlayersChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.setUnitChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadHangar"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_createLevelsValidator", 
    "_createSlotsValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
  ]
}

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createLevelsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_validator.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createSlotsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_validator.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_validator.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getVehiclesInfo"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator"
  ]
}

### last_stand.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_validator.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.UNIT_DIFFICULTY_LEVELS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.UNIT_LS_EXTRA_DATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.UNIT_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "BAN_IS_SET", 
    "COMMANDER_VEHICLE_NOT_SELECTED", 
    "CURFEW", 
    "FORT_DISABLED", 
    "HAS_FROZEN_VEHICLES", 
    "INVALID_TOTAL_LEVEL", 
    "IS_IN_ARENA", 
    "IS_IN_IDLE", 
    "IS_IN_PRE_ARENA", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MAX_TOTAL_LEVEL", 
    "MIN_SLOTS", 
    "MIN_TOTAL_LEVEL", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "NEED_PLAYERS_SEARCH", 
    "NOT_IN_SLOT", 
    "NOT_READY_IN_SLOTS", 
    "PLAY_LIMITS_IS_ACTIVE", 
    "RANK_RESTRICTION", 
    "ROTATION_GROUP_LOCKED", 
    "UNDEFINED", 
    "UNIT_INACTIVE_PERIPHERY_BATTLE", 
    "UNIT_INACTIVE_PERIPHERY_SORTIE", 
    "UNIT_INACTIVE_PERIPHERY_UNDEF", 
    "UNIT_IS_FULL", 
    "UNIT_IS_IN_PLAYERS_MATCHING", 
    "UNIT_IS_LOCKED", 
    "UNIT_MAINTENANCE", 
    "UNIT_MIN_CLAN_MEMBERS", 
    "UNIT_NOT_FULL", 
    "UNIT_WAITINGFORDATA", 
    "UNIT_WILL_SEARCH_PLAYERS", 
    "UNIT_WRONG_DATA", 
    "UNSUITABLE_VEHICLE", 
    "VEHICLES_GROUP_IS_FULL", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CREW_NOT_FULL", 
    "VEHICLE_INVALID_LEVEL", 
    "VEHICLE_IS_IN_BATTLE", 
    "VEHICLE_LIMITS", 
    "VEHICLE_NOT_SELECTED", 
    "VEHICLE_NOT_VALID", 
    "VEHICLE_NOT_VALID_FOR_EVENT", 
    "VEHICLE_RENT_IS_OVER", 
    "VEHICLE_WRONG_MODE", 
    "XP_PENALTY_VEHICLE_LEVELS", 
    "ZERO_TOTAL_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult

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

### last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult", 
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

### last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult", 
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

### last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult", 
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

### last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 340, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "layoutList", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrnentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "otherVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId", 
      "regionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "proxy", 
      "itemTypes", 
      "season", 
      "itemFilter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "defRoleLevel", 
      "skillsByIdxs", 
      "levelByIdxs", 
      "nativeVehsByIdxs", 
      "activateBrotherhood", 
      "skillLevelsByIdxs", 
      "skillsEfficiencyByIdxs", 
      "rolesBonusSkills", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "withOverrides"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleId", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "customState", 
      "ignoreDisabled", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProgressionItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setupIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkForRent"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle"
}

### last_stand.gui.prb_control.entities.squad.actions_validator.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "timeout"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.checkVehicleAbilitiesFull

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
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.g_currentVehicle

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

### last_stand.gui.prb_control.entities.squad.actions_validator.g_eventDispatcher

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

### last_stand.gui.prb_control.entities.squad.actions_validator.showBattleResult

- Kind: function
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/shared/event_dispatcher.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.actions_validator.wg_async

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
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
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

- last_stand.gui.prb_control.entities.squad.actions_validator.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.canStartSearch (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.cancelSearch (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.createPlatoon (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.destroyUI (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getChannelController (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getFunctionalState (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPermissions (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPopoverParams (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPrbEntity (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getQueueType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getSquadManStates (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInCoolDown (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInPlatoon (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInQueue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isInSearch (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.leavePlatoon (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.setPopoverParams (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.startSearch (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler._checkVehicleAmmo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler._isSquadHavePlayersInBattle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler._loadWindow (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler._updateSquadCtx (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler.setUnitChanged (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsHandler — INHERITS → gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsValidator — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadActionsValidator — INHERITS → gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadSettingsCtx — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadSettingsCtx.getArenaUniqueID (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.LastStandSquadSettingsCtx — INHERITS → gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.actions_validator.LastStandStateValidator — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.LastStandStateValidator._validate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.LastStandStateValidator — INHERITS → gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._checkVehicleAmmo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._getTeamReady (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._goToQueueUI (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._isSquadHavePlayersInBattle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._loadWindow (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._onKickedFromQueue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._setCreatorReady (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._showInviteSentMessage (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._updateSquadCtx (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler._validateUnitState (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.clear (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.execute (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.executeFini (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.executeInit (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.exitFromQueue (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.processInvites (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.setPlayerInfoChanged (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.setPlayersChanged (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler.setUnitChanged (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsHandler — INHERITS → gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createLevelsValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadActionsValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.SquadVehiclesValidator — INHERITS → gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.actions_validator.UNIT_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult._make (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult._replace (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__createModules (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._buildCrew (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._calcSellPrice (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._compare (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._getDescriptor (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._getShortInfo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._mayPurchase (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._parseCompDescr (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._parserOptDevs (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._sortByType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.calcCrewBonuses (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.checkUndamagedState (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.clearCustomState (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.clearPostProgression (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.copyCrew (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.createAppliedOutfits (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getAnchors (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getBonusCamo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getCrewWithSkills (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getCustomState (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getDisclaimerTag (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getExtraIconInfo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getGUIEmblemID (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getMechanics (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getNewC11nItems (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getOutfit (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getOutfitComponent (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getPerfectCrew (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getRentPackage (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getShopIcon (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getSimilarCrew (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getState (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getUnlocksDescr (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasBonusCamo (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasDisclaimer (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasLimitedRestore (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasLockMode (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasOutfit (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasStyle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.initCrew (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.installPostProgression (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.installPostProgressionItem (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoEquipFull (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoLoadFull (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCustomStateSet (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isGroupReady (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isPreviewAllowed (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRecentlyRestored (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRestoreAvailable (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRestorePossible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRoleSlotExists (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRotationApplied (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.mayPurchase (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.mayRent (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.mayRestore (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.postProgressionAvailability (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.setCustomOutfit (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.setCustomState (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.setOutfits (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.activeInNationGroup (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.ammoMaxSize (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.ammoMinSize (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.battleAbilities (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.battleBoosters (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.bonuses (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.buyPrices (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.canNotBeSold (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.canSell (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.canTradeIn (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.canTradeOff (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.chassis (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.clanLock (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.compactDescr (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.consumables (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.crew (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.crewIndices (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.currentSeasonRent (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.dailyXPFactor (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.discountPercentage (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.engine (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.fuelTank (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.fullDescription (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.groupIDs (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.gun (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasBattleTurrets (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasConsumables (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasCrew (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasModulesToSelect (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasNationGroup (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasOptionalDevices (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasRentPackages (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasShells (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.hasTurrets (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.health (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.icon (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.iconContour (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.iconSmall (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.iconUnique (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.iconUniqueLight (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.invID (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAlive (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAmmoEmpty (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAmmoFull (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoEquip (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoLoad (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoRentStyle (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoRepair (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAutoReturn (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isAwaitingBattle (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isBroken (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCollectible (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCrewFull (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCrewHidden (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isCrewLocked (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isDisabled (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isDisabledForBuy (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isEarnCrystals (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isElite (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isEquipmentLocked (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isEvent (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isExternalRent (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isFavorite (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isFreeExchange (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isFreeXpReserve (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isFullyElite (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isInBattle (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isInPrebattle (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isInUnit (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isLocked (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isModeHidden (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isObserver (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isOutfitLocked (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isPostProgressionActive (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isPostProgressionExists (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isPremium (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isPremiumIGR (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isPurchased (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isReadyToFight (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRentAvailable (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRentPromotion (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRentable (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRented (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRoleSlotActive (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isScout (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isSeasonRent (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isSecret (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isSelected (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isSpecial (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isStorageHidden (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isTelecom (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isTelecomDealOver (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isTelecomRent (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isTradeInAvailable (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isUnique (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isUnrecoverable (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isWheeledTech (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isWotPlus (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.isXPToTman (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.lastCrew (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.level (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.lock (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.longUserName (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.maxRentDuration (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.minRentDuration (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.minRentPrice (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.miscAttrs (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.modelState (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.modules (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.name (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.optDevices (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.outfits (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.postProgression (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.radio (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentCompensation (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentExpiryState (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentExpiryTime (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentLeftBattles (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentLeftTime (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentLeftWins (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentPackages (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentalIsActive (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rentalIsOver (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.repairCost (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.restorePrice (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.role (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.roleActions (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.roleActionsLabels (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.roleLabel (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rotationGroupIdx (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.rotationGroupNum (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.searchableShortUserName (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.searchableUserName (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.settings (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.setupLayouts (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.shells (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.shortUserName (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.tags (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.tradeOffPrice (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.turret (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.type (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.typeBigIconResource (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.typeDescr (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.typeOfLockingArena (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.typeUserName (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.unlockedBy (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.userName (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle.xp (Runtime property descriptor)
- last_stand.gui.prb_control.entities.squad.actions_validator.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.actions_validator — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- last_stand.gui.prb_control.entities.squad.actions_validator — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- last_stand.gui.prb_control.entities.squad.actions_validator — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:29Z | runtime_introspection | Read-only REPL inventory: 409 symbols and 401 relationships.
