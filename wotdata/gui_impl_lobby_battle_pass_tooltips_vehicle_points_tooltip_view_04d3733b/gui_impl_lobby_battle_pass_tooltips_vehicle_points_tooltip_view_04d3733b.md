# gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view runtime API

- Module: gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:46Z
- Symbols: 177
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "IBattlePassController", 
    "IItemsCache", 
    "R", 
    "RewardPointsModel", 
    "VehiclePointsTooltipView", 
    "VehiclePointsTooltipViewModel", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "g_prbLoader", 
    "getPreQueueName", 
    "getSupportedCurrentArenaBonusType", 
    "getWotPlusBattlePassTier", 
    "getWotPlusPerBattlePoints", 
    "isValidWotPlusTier"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController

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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getExternalPointsLose", 
    "getExternalPointsWin", 
    "getIsSpecial", 
    "getPointsLose", 
    "getPointsWin", 
    "getTopCount", 
    "setExternalPointsLose", 
    "setExternalPointsWin", 
    "setIsSpecial", 
    "setPointsLose", 
    "setPointsWin", 
    "setTopCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel.getExternalPointsLose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel.getExternalPointsWin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel.getIsSpecial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel.getPointsLose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel.getPointsWin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel.getTopCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel.setExternalPointsLose

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel.setExternalPointsWin

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel.setIsSpecial

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel.setPointsLose

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel.setPointsWin

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel.setTopCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_VehiclePointsTooltipView__battlePassController", 
    "_VehiclePointsTooltipView__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipView._onLoading

- Kind: method
- Signature: (self, intCD, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/vehicle_points_tooltip_view.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipView"
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_initialize", 
    "getBattleType", 
    "getIsElite", 
    "getIsSpecialVehicle", 
    "getIsWotPlusShown", 
    "getPointsCurrent", 
    "getPointsReward", 
    "getPointsTotal", 
    "getRewardPointsType", 
    "getVehicleLevel", 
    "getVehicleName", 
    "getVehicleType", 
    "rewardPoints", 
    "setBattleType", 
    "setIsElite", 
    "setIsSpecialVehicle", 
    "setIsWotPlusShown", 
    "setPointsCurrent", 
    "setPointsReward", 
    "setPointsTotal", 
    "setVehicleLevel", 
    "setVehicleName", 
    "setVehicleType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/vehicle_points_tooltip_view_model.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.getBattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/vehicle_points_tooltip_view_model.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.getIsElite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/vehicle_points_tooltip_view_model.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.getIsSpecialVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/vehicle_points_tooltip_view_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.getIsWotPlusShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/vehicle_points_tooltip_view_model.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.getPointsCurrent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/vehicle_points_tooltip_view_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.getPointsReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/vehicle_points_tooltip_view_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.getPointsTotal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/vehicle_points_tooltip_view_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.getRewardPointsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/vehicle_points_tooltip_view_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.getVehicleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/vehicle_points_tooltip_view_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.getVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/vehicle_points_tooltip_view_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/vehicle_points_tooltip_view_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.rewardPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel"
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.setBattleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/vehicle_points_tooltip_view_model.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.setIsElite

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/vehicle_points_tooltip_view_model.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.setIsSpecialVehicle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/vehicle_points_tooltip_view_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.setIsWotPlusShown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/vehicle_points_tooltip_view_model.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.setPointsCurrent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/vehicle_points_tooltip_view_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.setPointsReward

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/vehicle_points_tooltip_view_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.setPointsTotal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/vehicle_points_tooltip_view_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.setVehicleLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/vehicle_points_tooltip_view_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.setVehicleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/vehicle_points_tooltip_view_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/vehicle_points_tooltip_view_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.getPreQueueName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "queueType", 
      "lowercase"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.getSupportedCurrentArenaBonusType

- Kind: function
- Signature: (queueType=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "queueType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_helpers.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.getWotPlusBattlePassTier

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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.getWotPlusPerBattlePoints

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

### gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.isValidWotPlusTier

- Kind: function
- Signature: (tierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tierID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_wot_plus.py", 
    "first_line": 51, 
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

- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel.getExternalPointsLose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel.getExternalPointsWin (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel.getIsSpecial (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel.getPointsLose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel.getPointsWin (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel.getTopCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel.setExternalPointsLose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel.setExternalPointsWin (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel.setIsSpecial (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel.setPointsLose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel.setPointsWin (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel.setTopCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.RewardPointsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.getBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.getIsElite (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.getIsSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.getIsWotPlusShown (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.getPointsCurrent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.getPointsReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.getPointsTotal (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.getRewardPointsType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.getVehicleLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.getVehicleName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.setBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.setIsElite (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.setIsSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.setIsWotPlusShown (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.setPointsCurrent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.setPointsReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.setPointsTotal (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.setVehicleLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.setVehicleName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.setVehicleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel.rewardPoints (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipView — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.VehiclePointsTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.vehicle_points_tooltip_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:46Z | runtime_introspection | Read-only REPL inventory: 177 symbols and 174 relationships.
