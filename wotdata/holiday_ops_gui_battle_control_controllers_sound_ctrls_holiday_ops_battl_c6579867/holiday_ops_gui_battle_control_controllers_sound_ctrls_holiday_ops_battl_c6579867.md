# holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds runtime API

- Module: holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:51:39Z
- Symbols: 71
- Resources: 0

## Runtime symbols

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HO_SOUND_REMAPPING", 
    "HolidayOpsSoundController", 
    "IHolidayOpsController", 
    "SoundPlayersBattleController", 
    "WWISE", 
    "absolute_import", 
    "dependency"
  ]
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HO_SOUND_REMAPPING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_HolidayOpsSoundController__hoController", 
    "_initializeSoundPlayers", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController"
  ]
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController._initializeSoundPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/battle_control/controllers/sound_ctrls/holiday_ops_battle_sounds.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/battle_control/controllers/sound_ctrls/holiday_ops_battle_sounds.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/battle_control/controllers/sound_ctrls/holiday_ops_battle_sounds.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "objectType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "choiceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "initialResourceID", 
      "receivedResourceID", 
      "initialValue", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "toyID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isTriggered"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisited"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "menuName", 
      "tabName", 
      "isReset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "amount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController"
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SoundPlayersBattleController__destroyPlayers", 
    "_initializeSoundPlayers", 
    "_startPlayers", 
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController._SoundPlayersBattleController__destroyPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController._initializeSoundPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController._startPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 47, 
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

- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController._initializeSoundPlayers (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController.startControl (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController.stopControl (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.HolidayOpsSoundController — INHERITS → gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController (Runtime class __bases__)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController._SoundPlayersBattleController__destroyPlayers (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController._initializeSoundPlayers (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController._startPlayers (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController.getControllerID (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController.startControl (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController — DECLARES_METHOD → holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController.stopControl (Runtime class dictionary)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds.SoundPlayersBattleController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds — IMPORTS → WWISE (Runtime module namespace reference)
- holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:51:39Z | runtime_introspection | Read-only REPL inventory: 71 symbols and 71 relationships.
