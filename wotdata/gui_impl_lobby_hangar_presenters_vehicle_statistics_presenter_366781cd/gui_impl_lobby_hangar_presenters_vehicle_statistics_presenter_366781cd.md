# gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter runtime API

- Module: gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:40Z
- Symbols: 612
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "DEFAULT_PRESTIGE", 
    "EVENT_BUS_SCOPE", 
    "IBattlePassController", 
    "IItemsCache", 
    "IPlatoonController", 
    "IRentalsController", 
    "IRestBonusController", 
    "IWotPlusController", 
    "PRO_BOOSTED_VEHICLE", 
    "PRO_BOOST_PDATA_KEY", 
    "ProBoostUtils", 
    "R", 
    "RestBonusTooltip", 
    "SimpleTooltipContent", 
    "Vehicle", 
    "VehiclePointsTooltipView", 
    "VehicleStatisticModel", 
    "VehicleStatisticsModel", 
    "VehiclesStatisticsPresenter", 
    "ViewComponent", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "g_prbCtrlEvents", 
    "getCurrentGrade", 
    "getVehiclePrestigeMap", 
    "isFreeXpReserveLimitReached", 
    "iteritems", 
    "itervalues", 
    "logging", 
    "mapGradeIDToUI", 
    "typing"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.DEFAULT_PRESTIGE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "currentLevel", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "remainingPoints", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController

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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache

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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController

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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRentalsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "filterRentPackages", 
    "getRentPackagesInfo", 
    "getRentPriceOfPackage", 
    "onRentChangeNotify"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRentalsController.filterRentPackages

- Kind: method
- Signature: (self, rentPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRentalsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentPrices"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRentalsController.getRentPackagesInfo

- Kind: method
- Signature: (self, rentPrices, currentRentInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRentalsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rentPrices", 
      "currentRentInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRentalsController.getRentPriceOfPackage

- Kind: method
- Signature: (self, vehicle, rentType, packageID, package)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRentalsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicle", 
      "rentType", 
      "packageID", 
      "package"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "dailyXPFactor", 
    "getActualXPFactor", 
    "getDailyResetTime", 
    "getRestBonusExpiryTime", 
    "getXpFactor", 
    "hasActiveBattleQuest", 
    "isRestBonusQuestID", 
    "onUpdated", 
    "restBonusQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController.getActualXPFactor

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController.getDailyResetTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController.getRestBonusExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController.getXpFactor

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5758, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController.hasActiveBattleQuest

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController.isRestBonusQuestID

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController.restBonusQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "expirySecondsInFuture"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "device"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "orderSets"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.PRO_BOOSTED_VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.PRO_BOOST_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ProBoostUtils

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_QUEUE_TYPE_TO_ARENA_BONUS_TYPES", 
    "isGameModeCompatibleForProBoost"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ProBoostUtils.isGameModeCompatibleForProBoost

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ProBoostUtils", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.RestBonusTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_RestBonusTooltip__itemsCache", 
    "_RestBonusTooltip__restBonusController", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.RestBonusTooltip._onLoading

- Kind: method
- Signature: (self, intCD, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.RestBonusTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/rest_bonus_tooltip.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.RestBonusTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.RestBonusTooltip"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.SimpleTooltipContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.SimpleTooltipContent._onLoading

- Kind: method
- Signature: (self, header, body, note, alert)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.SimpleTooltipContent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "header", 
      "body", 
      "note", 
      "alert"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/tooltip_window.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.SimpleTooltipContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.SimpleTooltipContent"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle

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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclePointsTooltipView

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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclePointsTooltipView._onLoading

- Kind: method
- Signature: (self, intCD, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclePointsTooltipView", 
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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclePointsTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclePointsTooltipView"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "BRONZE", 
    "ENAMEL", 
    "GOLD", 
    "IRON", 
    "MAXIMUM", 
    "SILVER", 
    "UNDEFINED", 
    "_initialize", 
    "getBattlesCount", 
    "getBonusMultiplier", 
    "getBpProgress", 
    "getBpSpecial", 
    "getElite", 
    "getFromWotPlus", 
    "getId", 
    "getIntCD", 
    "getInventoryId", 
    "getIsFreeXpLimitReached", 
    "getMastery", 
    "getMaxBpScore", 
    "getNumberOfCrystalEarned", 
    "getNumberOfCrystalEarnedType", 
    "getOwn3DStyle", 
    "getPrestigeGrade", 
    "getPrestigeLevel", 
    "getPrestigeType", 
    "getProBoostActive", 
    "getRestBonusEnabled", 
    "getStateLevel", 
    "getStatus", 
    "getTooltipID", 
    "getWinsCount", 
    "getXp", 
    "setBattlesCount", 
    "setBonusMultiplier", 
    "setBpProgress", 
    "setBpSpecial", 
    "setElite", 
    "setFromWotPlus", 
    "setId", 
    "setIntCD", 
    "setInventoryId", 
    "setIsFreeXpLimitReached", 
    "setMastery", 
    "setMaxBpScore", 
    "setNumberOfCrystalEarned", 
    "setOwn3DStyle", 
    "setPrestigeGrade", 
    "setPrestigeLevel", 
    "setPrestigeType", 
    "setProBoostActive", 
    "setRestBonusEnabled", 
    "setStateLevel", 
    "setStatus", 
    "setTooltipID", 
    "setWinsCount", 
    "setXp"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getBonusMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getBpProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getBpSpecial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getElite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getFromWotPlus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getIntCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getInventoryId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getIsFreeXpLimitReached

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getMastery

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getMaxBpScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getNumberOfCrystalEarned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getNumberOfCrystalEarnedType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getOwn3DStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getPrestigeGrade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getPrestigeLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getPrestigeType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getProBoostActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getRestBonusEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getStateLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getTooltipID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getWinsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setBattlesCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setBonusMultiplier

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setBpProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setBpSpecial

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setElite

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setFromWotPlus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setIntCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setInventoryId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setIsFreeXpLimitReached

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setMastery

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setMaxBpScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setNumberOfCrystalEarned

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setOwn3DStyle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setPrestigeGrade

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setPrestigeLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setPrestigeType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setProBoostActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setRestBonusEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setStateLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setTooltipID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setWinsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setXp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistic_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_initialize", 
    "getStatistics", 
    "getStatisticsType", 
    "setStatistics"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistics_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel.getStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistics_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel.getStatisticsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistics_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel.setStatistics

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_statistics_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_VehiclesStatisticsPresenter__battlePass", 
    "_VehiclesStatisticsPresenter__convertToStatisticsModel", 
    "_VehiclesStatisticsPresenter__fillVehicles", 
    "_VehiclesStatisticsPresenter__getVehicleStatus", 
    "_VehiclesStatisticsPresenter__isVehicleProBoosted", 
    "_VehiclesStatisticsPresenter__itemsCache", 
    "_VehiclesStatisticsPresenter__onBPVehiclesPointsUpdated", 
    "_VehiclesStatisticsPresenter__onPlatoonMembersUpdate", 
    "_VehiclesStatisticsPresenter__onPrbSwitch", 
    "_VehiclesStatisticsPresenter__onRestBonusUpdated", 
    "_VehiclesStatisticsPresenter__onUpdateVehicles", 
    "_VehiclesStatisticsPresenter__onVehicleClientStateChanged", 
    "_VehiclesStatisticsPresenter__onWotPlusDataChanged", 
    "_VehiclesStatisticsPresenter__platoonCtrl", 
    "_VehiclesStatisticsPresenter__rentalsCtrl", 
    "_VehiclesStatisticsPresenter__restBonusCtrl", 
    "_VehiclesStatisticsPresenter__updateVehicles", 
    "_VehiclesStatisticsPresenter__wotPlusCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getDailyXPFactor", 
    "_getEvents", 
    "_getMaxBpScore", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__convertToStatisticsModel

- Kind: method
- Signature: (self, vehicle, accountRandomStats, prestigeLevel, isProBoosted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicle", 
      "accountRandomStats", 
      "prestigeLevel", 
      "isProBoosted"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__fillVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__getVehicleStatus

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__isVehicleProBoosted

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onBPVehiclesPointsUpdated

- Kind: method
- Signature: (self, updates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "updates"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPlatoonMembersUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPrbSwitch

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onRestBonusUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onUpdateVehicles

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onVehicleClientStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onWotPlusDataChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__updateVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._getDailyXPFactor

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._getMaxBpScore

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_statistics_presenter.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.getCurrentGrade

- Kind: function
- Signature: (currentLvl, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "currentLvl", 
      "vehCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prestige/prestige_helpers.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.getVehiclePrestigeMap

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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.isFreeXpReserveLimitReached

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

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.iteritems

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
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.itervalues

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
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.mapGradeIDToUI

- Kind: function
- Signature: (gradeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gradeID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prestige/prestige_helpers.py", 
    "first_line": 63, 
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

- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRentalsController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRentalsController.filterRentPackages (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRentalsController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRentalsController.getRentPackagesInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRentalsController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRentalsController.getRentPriceOfPackage (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRentalsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController.getActualXPFactor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController.getDailyResetTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController.getRestBonusExpiryTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController.getXpFactor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController.hasActiveBattleQuest (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController.isRestBonusQuestID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController.dailyXPFactor (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController.restBonusQuests (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IRestBonusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ProBoostUtils — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ProBoostUtils.isGameModeCompatibleForProBoost (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ProBoostUtils — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.RestBonusTooltip — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.RestBonusTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.RestBonusTooltip — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.RestBonusTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.RestBonusTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.SimpleTooltipContent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.SimpleTooltipContent._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.SimpleTooltipContent — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.SimpleTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.SimpleTooltipContent — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclePointsTooltipView — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclePointsTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclePointsTooltipView — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclePointsTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclePointsTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getBonusMultiplier (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getBpProgress (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getBpSpecial (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getElite (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getFromWotPlus (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getIntCD (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getInventoryId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getIsFreeXpLimitReached (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getMastery (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getMaxBpScore (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getNumberOfCrystalEarned (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getNumberOfCrystalEarnedType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getOwn3DStyle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getPrestigeGrade (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getPrestigeLevel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getPrestigeType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getProBoostActive (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getRestBonusEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getStateLevel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getStatus (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getTooltipID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getWinsCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.getXp (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setBattlesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setBonusMultiplier (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setBpProgress (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setBpSpecial (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setElite (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setFromWotPlus (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setIntCD (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setInventoryId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setIsFreeXpLimitReached (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setMastery (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setMaxBpScore (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setNumberOfCrystalEarned (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setOwn3DStyle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setPrestigeGrade (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setPrestigeLevel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setPrestigeType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setProBoostActive (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setRestBonusEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setStateLevel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setStatus (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setTooltipID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setWinsCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel.setXp (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel.getStatistics (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel.getStatisticsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel.setStatistics (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehicleStatisticsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__convertToStatisticsModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__fillVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__getVehicleStatus (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__isVehicleProBoosted (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onBPVehiclesPointsUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPlatoonMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onPrbSwitch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onRestBonusUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onUpdateVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onVehicleClientStateChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__onWotPlusDataChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._VehiclesStatisticsPresenter__updateVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._getDailyXPFactor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._getMaxBpScore (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.VehiclesStatisticsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._buildCrew (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._compare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._getDescriptor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._getShortInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._mayPurchase (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._sortByType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.clearCustomState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.copyCrew (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getAnchors (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getCustomState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getMechanics (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getRentPackage (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getShopIcon (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasLockMode (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasStyle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.initCrew (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.installPostProgression (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isGroupReady (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.mayPurchase (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.mayRent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.mayRestore (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.setCustomState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.setOutfits (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.battleAbilities (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.battleBoosters (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.bonuses (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.buyPrices (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.canSell (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.canTradeIn (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.canTradeOff (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.chassis (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.clanLock (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.compactDescr (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.consumables (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.crew (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.crewIndices (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.discountPercentage (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.engine (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.fuelTank (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.fullDescription (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.groupIDs (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.gun (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasConsumables (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasCrew (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasShells (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.hasTurrets (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.health (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.icon (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.iconContour (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.iconSmall (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.iconUnique (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.invID (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAlive (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isBroken (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isCollectible (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isCrewFull (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isDisabled (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isElite (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isEvent (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isExternalRent (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isFavorite (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isFullyElite (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isInBattle (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isInUnit (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isLocked (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isModeHidden (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isObserver (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isPremium (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isPurchased (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRentable (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRented (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isScout (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isSecret (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isSelected (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isSpecial (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isTelecom (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isUnique (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isWotPlus (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.isXPToTman (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.lastCrew (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.level (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.lock (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.longUserName (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.minRentDuration (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.minRentPrice (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.miscAttrs (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.modelState (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.modules (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.name (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.optDevices (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.outfits (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.postProgression (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.radio (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentCompensation (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentPackages (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.repairCost (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.restorePrice (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.role (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.roleActions (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.roleLabel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.searchableUserName (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.settings (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.setupLayouts (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.shells (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.shortUserName (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.tags (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.turret (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.type (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.typeDescr (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.typeUserName (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.unlockedBy (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.userName (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle.xp (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter — EXPOSES_RUNTIME_INSTANCE → gui.prestige.prestige_helpers.PrestigeVehiclesDossiersCut (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_statistics_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:40Z | runtime_introspection | Read-only REPL inventory: 612 symbols and 607 relationships.
