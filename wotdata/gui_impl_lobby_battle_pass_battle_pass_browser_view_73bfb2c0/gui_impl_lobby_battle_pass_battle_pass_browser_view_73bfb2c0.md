# gui.impl.lobby.battle_pass.battle_pass_browser_view runtime API

- Module: gui.impl.lobby.battle_pass.battle_pass_browser_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:29Z
- Symbols: 139
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_pass.battle_pass_browser_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BattlePassBrowserView", 
    "BattlePassWebApi", 
    "IBattlePassController", 
    "SoundStateWebApi", 
    "WebView", 
    "absolute_import", 
    "dependency", 
    "sound_web_api", 
    "switchHangarOverlaySoundFilter", 
    "ui_web_api", 
    "webApiCollection"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BattlePassBrowserView__battlePassController", 
    "_BattlePassBrowserView__onSettingsChange", 
    "_dispose", 
    "_populate", 
    "webHandlers"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.web_view.WebView"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView._BattlePassBrowserView__onSettingsChange

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_browser_view.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_browser_view.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_browser_view.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView.webHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_browser_view.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BattlePassWebApi__battlePass", 
    "_BattlePassWebApi__getTankmenScreenID", 
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "finishBattlePassPurchase", 
    "getHandlers", 
    "handleGetInfo", 
    "handleShowView", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi._BattlePassWebApi__getTankmenScreenID

- Kind: method
- Signature: (self, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/battle_pass/__init__.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi.finishBattlePassPurchase

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi.handleGetInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi.handleShowView

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController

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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ON_EXIT_STATES", 
    "_soundStateFini", 
    "getHandlers", 
    "setSoundState", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi._soundStateFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/sound/__init__.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi.setSoundState

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_WebView__browserCtrl", 
    "_WebView__handleBrowserClose", 
    "_WebView__loadBrowser", 
    "_WebView__loadBrowserAS", 
    "_WebView__showBrowser", 
    "_WebView__updateSkipEscape", 
    "_dispose", 
    "_getUrl", 
    "_onError", 
    "_onRegisterFlashComponent", 
    "_onUnregisterFlashComponent", 
    "_populate", 
    "_refresh", 
    "getBackUrl", 
    "getBrowser", 
    "onCloseBtnClick", 
    "onEscapePress", 
    "onFocusChange", 
    "viewSize", 
    "webHandlers", 
    "webHandlersReplacements"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BrowserScreenMeta.BrowserScreenMeta"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._WebView__handleBrowserClose

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._WebView__loadBrowser

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView", 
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

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._WebView__loadBrowserAS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._WebView__showBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._WebView__updateSkipEscape

- Kind: method
- Signature: (self, skipEscape)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skipEscape"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._getUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._onError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.getBackUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.getBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.onCloseBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.onEscapePress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.onFocusChange

- Kind: method
- Signature: (self, hasFocus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hasFocus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.viewSize

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.webHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/web_view.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.webHandlersReplacements

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView"
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.switchHangarOverlaySoundFilter

- Kind: function
- Signature: (on=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "on"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/sounds/filters.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.battle_pass_browser_view.webApiCollection

- Kind: function
- Signature: (*apiProviders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView._BattlePassBrowserView__onSettingsChange (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView._dispose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView._populate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView.webHandlers (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassBrowserView — INHERITS → gui.Scaleform.daapi.view.lobby.shared.web_view.WebView (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi._BattlePassWebApi__getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi.finishBattlePassPurchase (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi.getHandlers (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi.handleGetInfo (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi.handleShowView (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.BattlePassWebApi — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi._soundStateFini (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi.getHandlers (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi.setSoundState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.SoundStateWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._WebView__handleBrowserClose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._WebView__loadBrowser (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._WebView__loadBrowserAS (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._WebView__showBrowser (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._WebView__updateSkipEscape (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._dispose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._getUrl (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._onError (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._onRegisterFlashComponent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._onUnregisterFlashComponent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._populate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView._refresh (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.getBackUrl (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.getBrowser (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.onCloseBtnClick (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.onEscapePress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.onFocusChange (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.viewSize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.webHandlers (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView.webHandlersReplacements (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_browser_view.WebView — INHERITS → gui.Scaleform.daapi.view.meta.BrowserScreenMeta.BrowserScreenMeta (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_browser_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.battle_pass_browser_view — IMPORTS → web.web_client_api.sound (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.battle_pass_browser_view — IMPORTS → web.web_client_api.ui (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:29Z | runtime_introspection | Read-only REPL inventory: 139 symbols and 139 relationships.
