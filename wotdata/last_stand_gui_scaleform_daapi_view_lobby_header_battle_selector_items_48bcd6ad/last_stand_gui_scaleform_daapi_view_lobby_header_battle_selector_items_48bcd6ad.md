# last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items runtime API

- Module: last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:02:15Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AccountSettingsKeys", 
    "ILSController", 
    "LSSquadItem", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "R", 
    "SELECTOR_BATTLE_TYPES", 
    "_LSItem", 
    "absolute_import", 
    "addLastStandSquadType", 
    "addLastStandType", 
    "backport", 
    "battle_selector_items", 
    "dependency", 
    "getSettings"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.AccountSettingsKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AMMO_PANEL_PRESET", 
    "AWARD_UNLOCK_LEVELS", 
    "CAROUSEL_FILTER_DEF", 
    "CHAT_FIRST_SEEN", 
    "EVENT_KEY", 
    "FAVORITES_VEHICLE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "IS_EVENT_NEW", 
    "IS_VOIP_IN_BATTLE_ACTIVATED", 
    "META_INTRO_VIEW_SHOWED", 
    "PERSISTENT_EVENT_KEY", 
    "PROMO_SCREEN_SHOWED", 
    "SELECTED_LEVEL", 
    "SOUND", 
    "STORY_POINT_VOICEOVER_MUTED", 
    "UNLOCK_LEVELS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController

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

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController", 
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

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController", 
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

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController", 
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

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController", 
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

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController", 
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

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController", 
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

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController", 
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

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController", 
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

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController", 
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

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController", 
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

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController", 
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

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController", 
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

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController", 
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

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController", 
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

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController", 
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

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController", 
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

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController", 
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

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController"
}

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController", 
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

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController", 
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

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController", 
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

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.LSSquadItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_isKnownBattleType", 
    "_update", 
    "getSmallIcon", 
    "hasSparksAnimation", 
    "isShowEventIndication", 
    "lsCtrl"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.LSSquadItem._isKnownBattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.LSSquadItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.LSSquadItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.LSSquadItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.LSSquadItem.getSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.LSSquadItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.LSSquadItem.hasSparksAnimation

- Kind: method
- Signature: (self, isNewbie, hasEventIndication)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.LSSquadItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isNewbie", 
      "hasEventIndication"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.LSSquadItem.isShowEventIndication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.LSSquadItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME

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

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_TYPE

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
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.QUEUE_TYPE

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

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LAST_STAND", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_isKnownBattleType", 
    "_update", 
    "getLargerIcon", 
    "getSmallIcon", 
    "hasSparksAnimation", 
    "isRandomBattle", 
    "isShowEventIndication", 
    "lsCtrl", 
    "squadIcon"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem._isKnownBattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem._update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem.getLargerIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem.getSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem.hasSparksAnimation

- Kind: method
- Signature: (self, isNewbie, hasEventIndication)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isNewbie", 
      "hasEventIndication"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem.isRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem.isShowEventIndication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem.squadIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem"
}

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.addLastStandSquadType

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "items"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.addLastStandType

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "items"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/header/battle_selector_items.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.getSettings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "ls26.2_keys_EU"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/ls_account_settings.py", 
    "first_line": 59, 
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

- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.AccountSettingsKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.LSSquadItem — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.LSSquadItem._isKnownBattleType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.LSSquadItem — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.LSSquadItem._update (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.LSSquadItem — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.LSSquadItem.getSmallIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.LSSquadItem — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.LSSquadItem.hasSparksAnimation (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.LSSquadItem — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.LSSquadItem.isShowEventIndication (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.LSSquadItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_TYPE — INHERITS → constants.PREBATTLE_TYPE (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.QUEUE_TYPE — INHERITS → constants.QUEUE_TYPE (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.QUEUE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES — INHERITS → gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem._isKnownBattleType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem._update (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem.getLargerIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem.getSmallIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem.hasSparksAnimation (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem.isRandomBattle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem.isShowEventIndication (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem.squadIcon (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items._LSItem — INHERITS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items — IMPORTS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.lobby.header.battle_selector_items — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:02:15Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 49 relationships.
