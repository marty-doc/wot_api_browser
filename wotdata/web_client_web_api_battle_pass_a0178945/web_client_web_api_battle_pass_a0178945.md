# web.client_web_api.battle_pass runtime API

- Module: web.client_web_api.battle_pass
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:23Z
- Symbols: 123
- Resources: 0

## Runtime symbols

### web.client_web_api.battle_pass

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BattlePassEventHandler", 
    "C2WHandler", 
    "EventsHandler", 
    "IBattlePassController", 
    "absolute_import", 
    "c2w", 
    "dependency", 
    "formatBattlePassInfo"
  ]
}

### web.client_web_api.battle_pass.BattlePassEventHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BattlePassEventHandler__battlePass", 
    "_BattlePassEventHandler__sendInfo", 
    "_getEvents", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler", 
    "helpers.events_handler.EventsHandler"
  ]
}

### web.client_web_api.battle_pass.BattlePassEventHandler._BattlePassEventHandler__sendInfo

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.BattlePassEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.client_web_api.battle_pass.BattlePassEventHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.BattlePassEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/battle_pass/__init__.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.BattlePassEventHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.BattlePassEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/battle_pass/__init__.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.BattlePassEventHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.BattlePassEventHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/battle_pass/__init__.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.C2WHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_C2WHandler__cachePrevious", 
    "_C2WHandler__hashedEvent", 
    "_C2WHandler__isDuplicate", 
    "_sendWebEvent", 
    "fini", 
    "init", 
    "preventIdentical"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.client_web_api.battle_pass.C2WHandler._C2WHandler__cachePrevious

- Kind: method
- Signature: (self, eTime, eType, eData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.C2WHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eTime", 
      "eType", 
      "eData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.C2WHandler._C2WHandler__hashedEvent

- Kind: method
- Signature: (webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.C2WHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "webEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.C2WHandler._C2WHandler__isDuplicate

- Kind: method
- Signature: (self, eTime, eType, eData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.C2WHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eTime", 
      "eType", 
      "eData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.C2WHandler._sendWebEvent

- Kind: method
- Signature: (self, webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.C2WHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "webEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.C2WHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.C2WHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.C2WHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.C2WHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.C2WHandler.preventIdentical

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.battle_pass.C2WHandler"
}

### web.client_web_api.battle_pass.EventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.client_web_api.battle_pass.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 112, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### web.client_web_api.battle_pass.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "fromLevel", 
      "toLevel", 
      "awardType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2771, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "fromLevel", 
      "toLevel", 
      "awardType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameMode", 
      "vehCompDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameMode", 
      "vehCompDesc", 
      "needPlacesWithoutPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "29", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterID", 
      "points", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "level", 
      "awardType", 
      "needSort"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "awardType", 
      "chapterId", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterId", 
      "awardType", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanGroupName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2790, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.battle_pass.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isWaiting"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.c2w

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "preventIdentical"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/web/client_web_api/api.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.client_web_api.battle_pass.formatBattlePassInfo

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- web.client_web_api.battle_pass.BattlePassEventHandler — DECLARES_METHOD → web.client_web_api.battle_pass.BattlePassEventHandler._BattlePassEventHandler__sendInfo (Runtime class dictionary)
- web.client_web_api.battle_pass.BattlePassEventHandler — DECLARES_METHOD → web.client_web_api.battle_pass.BattlePassEventHandler._getEvents (Runtime class dictionary)
- web.client_web_api.battle_pass.BattlePassEventHandler — DECLARES_METHOD → web.client_web_api.battle_pass.BattlePassEventHandler.fini (Runtime class dictionary)
- web.client_web_api.battle_pass.BattlePassEventHandler — DECLARES_METHOD → web.client_web_api.battle_pass.BattlePassEventHandler.init (Runtime class dictionary)
- web.client_web_api.battle_pass.BattlePassEventHandler — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- web.client_web_api.battle_pass.BattlePassEventHandler — INHERITS → web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.battle_pass.C2WHandler — DECLARES_METHOD → web.client_web_api.battle_pass.C2WHandler._C2WHandler__cachePrevious (Runtime class dictionary)
- web.client_web_api.battle_pass.C2WHandler — DECLARES_METHOD → web.client_web_api.battle_pass.C2WHandler._C2WHandler__hashedEvent (Runtime class dictionary)
- web.client_web_api.battle_pass.C2WHandler — DECLARES_METHOD → web.client_web_api.battle_pass.C2WHandler._C2WHandler__isDuplicate (Runtime class dictionary)
- web.client_web_api.battle_pass.C2WHandler — DECLARES_METHOD → web.client_web_api.battle_pass.C2WHandler._sendWebEvent (Runtime class dictionary)
- web.client_web_api.battle_pass.C2WHandler — DECLARES_METHOD → web.client_web_api.battle_pass.C2WHandler.fini (Runtime class dictionary)
- web.client_web_api.battle_pass.C2WHandler — DECLARES_METHOD → web.client_web_api.battle_pass.C2WHandler.init (Runtime class dictionary)
- web.client_web_api.battle_pass.C2WHandler — DECLARES_PROPERTY → web.client_web_api.battle_pass.C2WHandler.preventIdentical (Runtime property descriptor)
- web.client_web_api.battle_pass.C2WHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- web.client_web_api.battle_pass.EventsHandler — DECLARES_METHOD → web.client_web_api.battle_pass.EventsHandler._getCallbacks (Runtime class dictionary)
- web.client_web_api.battle_pass.EventsHandler — DECLARES_METHOD → web.client_web_api.battle_pass.EventsHandler._getEvents (Runtime class dictionary)
- web.client_web_api.battle_pass.EventsHandler — DECLARES_METHOD → web.client_web_api.battle_pass.EventsHandler._getListeners (Runtime class dictionary)
- web.client_web_api.battle_pass.EventsHandler — DECLARES_METHOD → web.client_web_api.battle_pass.EventsHandler._getRestrictions (Runtime class dictionary)
- web.client_web_api.battle_pass.EventsHandler — DECLARES_METHOD → web.client_web_api.battle_pass.EventsHandler._subscribe (Runtime class dictionary)
- web.client_web_api.battle_pass.EventsHandler — DECLARES_METHOD → web.client_web_api.battle_pass.EventsHandler._unsubscribe (Runtime class dictionary)
- web.client_web_api.battle_pass.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.activateChapter (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getChapterConfig (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getChapterIDs (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getChapterIndex (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getChapterState (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getFreePoints (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getLevelPoints (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getLevelProgression (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getRewardLogic (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getRewardTypes (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getSeasonID (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getSeasonNum (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getSingleAward (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getState (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getStylesConfig (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.hasExtra (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isActive (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isBought (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isChapterActive (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isChapterExists (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isCompleted (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isDisabled (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isEnabled (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isExtraChapter (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isFinalLevel (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isHoliday (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isPaused (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isRareLevel (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isValidBattleType (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isVisible (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.takeAllRewards (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — DECLARES_METHOD → web.client_web_api.battle_pass.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- web.client_web_api.battle_pass.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.client_web_api.battle_pass — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:23Z | runtime_introspection | Read-only REPL inventory: 123 symbols and 122 relationships.
