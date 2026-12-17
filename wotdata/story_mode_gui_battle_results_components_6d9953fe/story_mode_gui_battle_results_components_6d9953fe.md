# story_mode.gui.battle_results.components runtime API

- Module: story_mode.gui.battle_results.components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:00Z
- Symbols: 164
- Resources: 0

## Runtime symbols

### story_mode.gui.battle_results.components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "FinishReasonItem", 
    "FinishResultItem", 
    "IBattlePassController", 
    "IStoryModeController", 
    "IsForceOnboardingItem", 
    "MissionIdItem", 
    "ProgressionInfoItem", 
    "R", 
    "RewardsBlock", 
    "VehicleBlock", 
    "VehicleNameItem", 
    "absolute_import", 
    "base", 
    "dependency", 
    "getNonQuestBonuses", 
    "getRewardList", 
    "getUserName", 
    "mergeBonuses", 
    "missionsSchema", 
    "vehicles", 
    "viewitems"
  ]
}

### story_mode.gui.battle_results.components.FinishReasonItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### story_mode.gui.battle_results.components.FinishReasonItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.FinishReasonItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_results/components.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.FinishResultItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### story_mode.gui.battle_results.components.FinishResultItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.FinishResultItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_results/components.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IBattlePassController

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

### story_mode.gui.battle_results.components.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IBattlePassController", 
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

### story_mode.gui.battle_results.components.IStoryModeController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "awardShown", 
    "chooseSelectedMissionId", 
    "exitQueue", 
    "filterMissions", 
    "getFirstMission", 
    "getNextMission", 
    "goToBattle", 
    "goToHangar", 
    "goToQueue", 
    "isAnyTaskNotCompleted", 
    "isEnabled", 
    "isEventEntryPointVisible", 
    "isEventMissionSuitable", 
    "isFirstTaskNotCompleted", 
    "isInPrb", 
    "isMissionCompleted", 
    "isMissionLocked", 
    "isMissionTaskCompleted", 
    "isNewNeededForNewbies", 
    "isNewbieGuidanceNeeded", 
    "isOnboarding", 
    "isQuittingBattle", 
    "isSelectedMissionLocked", 
    "isSelectedMissionOnboarding", 
    "isShowActiveModeState", 
    "missions", 
    "needToShowAward", 
    "newMissionIdForNewbies", 
    "onMissionsConfigUpdated", 
    "onOutroVideoComplete", 
    "onSettingsUpdated", 
    "onSyncDataUpdated", 
    "popMissionProgressDiff", 
    "popWaitingToBeShownAwardData", 
    "quitBattle", 
    "selectedMissionId", 
    "setNewForNewbiesSeen", 
    "settings", 
    "startBattleMusic", 
    "startMusic", 
    "stopBattleMusic", 
    "stopMusic", 
    "storyModeInfoPageKey", 
    "switchPrb"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### story_mode.gui.battle_results.components.IStoryModeController.awardShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.chooseSelectedMissionId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.exitQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.filterMissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.getFirstMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.getNextMission

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.goToBattle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.goToHangar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guiCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.goToQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.isAnyTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.isEventEntryPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.isEventMissionSuitable

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.isFirstTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.isInPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.isMissionCompleted

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.isMissionLocked

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mission"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.isMissionTaskCompleted

- Kind: method
- Signature: (self, missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "missionId", 
      "taskId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.isNewNeededForNewbies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.isNewbieGuidanceNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.isOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController"
}

### story_mode.gui.battle_results.components.IStoryModeController.isQuittingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController"
}

### story_mode.gui.battle_results.components.IStoryModeController.isSelectedMissionLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.isSelectedMissionOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController"
}

### story_mode.gui.battle_results.components.IStoryModeController.isShowActiveModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.missions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController"
}

### story_mode.gui.battle_results.components.IStoryModeController.needToShowAward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController"
}

### story_mode.gui.battle_results.components.IStoryModeController.newMissionIdForNewbies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController"
}

### story_mode.gui.battle_results.components.IStoryModeController.onOutroVideoComplete

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.popMissionProgressDiff

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.popWaitingToBeShownAwardData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.quitBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.selectedMissionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController"
}

### story_mode.gui.battle_results.components.IStoryModeController.setNewForNewbiesSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController"
}

### story_mode.gui.battle_results.components.IStoryModeController.startBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.startMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.stopBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.stopMusic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceStop"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IStoryModeController.storyModeInfoPageKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController"
}

### story_mode.gui.battle_results.components.IStoryModeController.switchPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IStoryModeController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/skeletons/story_mode_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.IsForceOnboardingItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### story_mode.gui.battle_results.components.IsForceOnboardingItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.IsForceOnboardingItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_results/components.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.MissionIdItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### story_mode.gui.battle_results.components.MissionIdItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.MissionIdItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_results/components.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.ProgressionInfoItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### story_mode.gui.battle_results.components.ProgressionInfoItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.ProgressionInfoItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_results/components.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.RewardsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_battlePass", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### story_mode.gui.battle_results.components.RewardsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.RewardsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_results/components.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.VehicleBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### story_mode.gui.battle_results.components.VehicleBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.VehicleBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_results/components.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.VehicleNameItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_convert", 
    "_storyModeCtrl"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### story_mode.gui.battle_results.components.VehicleNameItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.components.VehicleNameItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_results/components.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.getNonQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "name", 
      "value", 
      "bonusesDict", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.getRewardList

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "progressInfo", 
      "isBattlePassActive", 
      "forBattleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "story_mode/scripts/client/story_mode/gui/shared/utils.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.getUserName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleType", 
      "textPrefix"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 3071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.mergeBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 4012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.components.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode.gui.battle_results.components.FinishReasonItem — DECLARES_METHOD → story_mode.gui.battle_results.components.FinishReasonItem._convert (Runtime class dictionary)
- story_mode.gui.battle_results.components.FinishReasonItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- story_mode.gui.battle_results.components.FinishResultItem — DECLARES_METHOD → story_mode.gui.battle_results.components.FinishResultItem._convert (Runtime class dictionary)
- story_mode.gui.battle_results.components.FinishResultItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.activateChapter (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getChapterConfig (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getChapterIDs (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getChapterIndex (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getChapterState (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getFreePoints (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getLevelPoints (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getLevelProgression (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getRewardLogic (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getRewardTypes (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getSeasonID (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getSeasonNum (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getSingleAward (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getState (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getStylesConfig (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.hasExtra (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isActive (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isBought (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isChapterActive (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isChapterExists (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isCompleted (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isDisabled (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isEnabled (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isExtraChapter (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isFinalLevel (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isHoliday (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isPaused (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isRareLevel (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isValidBattleType (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isVisible (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.takeAllRewards (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — DECLARES_METHOD → story_mode.gui.battle_results.components.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- story_mode.gui.battle_results.components.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_METHOD → story_mode.gui.battle_results.components.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.battle_results.components.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.battle_results.components.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.battle_results.components.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.battle_results.components.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.battle_results.components.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.battle_results.components.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.battle_results.components.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.battle_results.components.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.battle_results.components.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.battle_results.components.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.battle_results.components.IStoryModeController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.battle_results.components.IsForceOnboardingItem — DECLARES_METHOD → story_mode.gui.battle_results.components.IsForceOnboardingItem._convert (Runtime class dictionary)
- story_mode.gui.battle_results.components.IsForceOnboardingItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- story_mode.gui.battle_results.components.MissionIdItem — DECLARES_METHOD → story_mode.gui.battle_results.components.MissionIdItem._convert (Runtime class dictionary)
- story_mode.gui.battle_results.components.MissionIdItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- story_mode.gui.battle_results.components.ProgressionInfoItem — DECLARES_METHOD → story_mode.gui.battle_results.components.ProgressionInfoItem._convert (Runtime class dictionary)
- story_mode.gui.battle_results.components.ProgressionInfoItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- story_mode.gui.battle_results.components.RewardsBlock — DECLARES_METHOD → story_mode.gui.battle_results.components.RewardsBlock.setRecord (Runtime class dictionary)
- story_mode.gui.battle_results.components.RewardsBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- story_mode.gui.battle_results.components.VehicleBlock — DECLARES_METHOD → story_mode.gui.battle_results.components.VehicleBlock.setRecord (Runtime class dictionary)
- story_mode.gui.battle_results.components.VehicleBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- story_mode.gui.battle_results.components.VehicleNameItem — DECLARES_METHOD → story_mode.gui.battle_results.components.VehicleNameItem._convert (Runtime class dictionary)
- story_mode.gui.battle_results.components.VehicleNameItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- story_mode.gui.battle_results.components — IMPORTS → gui.battle_results.components.base (Runtime module namespace reference)
- story_mode.gui.battle_results.components — IMPORTS → helpers.dependency (Runtime module namespace reference)
- story_mode.gui.battle_results.components — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:00Z | runtime_introspection | Read-only REPL inventory: 164 symbols and 161 relationships.
