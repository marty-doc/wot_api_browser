# gui.filters.battle_pass_carousel_filter runtime API

- Module: gui.filters.battle_pass_carousel_filter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:45:37Z
- Symbols: 139
- Resources: 0

## Runtime symbols

### gui.filters.battle_pass_carousel_filter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BATTLEPASS_CAROUSEL_FILTER_1", 
    "BATTLEPASS_CAROUSEL_FILTER_CLIENT_1", 
    "BattlePassCarouselFilter", 
    "BattlePassCriteriesGroup", 
    "BattlePassFilterConsts", 
    "CAROUSEL_FILTER_1", 
    "CAROUSEL_FILTER_2", 
    "CAROUSEL_FILTER_3", 
    "CAROUSEL_FILTER_CLIENT_1", 
    "CarouselFilter", 
    "CustomizationCriteriesGroup", 
    "EventCriteriesGroup", 
    "IBattlePassController", 
    "REQ_CRITERIA", 
    "dependency"
  ]
}

### gui.filters.battle_pass_carousel_filter.BATTLEPASS_CAROUSEL_FILTER_1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.filters.battle_pass_carousel_filter.BATTLEPASS_CAROUSEL_FILTER_CLIENT_1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattlePassCarouselFilter__battlePassController", 
    "load", 
    "save"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CarouselFilter"
  ]
}

### gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter"
}

### gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter"
}

### gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattlePassCriteriesGroup__addGeneralBattlePassCriteria", 
    "_BattlePassCriteriesGroup__battlePassController", 
    "_BattlePassCriteriesGroup__isCommonProgression", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CustomizationCriteriesGroup"
  ]
}

### gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup._BattlePassCriteriesGroup__addGeneralBattlePassCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup"
}

### gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup._BattlePassCriteriesGroup__isCommonProgression

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup"
}

### gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup.update

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup"
}

### gui.filters.battle_pass_carousel_filter.BattlePassFilterConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FILTERS_KEYS", 
    "FILTER_KEY_COMMON", 
    "FILTER_KEY_SEASON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.filters.battle_pass_carousel_filter.CAROUSEL_FILTER_1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.filters.battle_pass_carousel_filter.CAROUSEL_FILTER_2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.filters.battle_pass_carousel_filter.CAROUSEL_FILTER_3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.filters.battle_pass_carousel_filter.CAROUSEL_FILTER_CLIENT_1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.filters.battle_pass_carousel_filter.CarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_CarouselFilter__getCurrentVehicleClasses", 
    "_CarouselFilter__resetRoles", 
    "_getFromServerStorage", 
    "_saveToServer", 
    "_setCriteriaGroups", 
    "load", 
    "save", 
    "settingsCore", 
    "switch"
  ], 
  "bases": [
    "gui.filters.carousel_filter._CarouselFilter"
  ]
}

### gui.filters.battle_pass_carousel_filter.CarouselFilter._CarouselFilter__getCurrentVehicleClasses

- Kind: method
- Signature: (self, updateDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.CarouselFilter"
}

### gui.filters.battle_pass_carousel_filter.CarouselFilter._CarouselFilter__resetRoles

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.CarouselFilter"
}

### gui.filters.battle_pass_carousel_filter.CarouselFilter._getFromServerStorage

- Kind: method
- Signature: (self, defaultFilters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.CarouselFilter"
}

### gui.filters.battle_pass_carousel_filter.CarouselFilter._saveToServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.CarouselFilter"
}

### gui.filters.battle_pass_carousel_filter.CarouselFilter._setCriteriaGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.CarouselFilter"
}

### gui.filters.battle_pass_carousel_filter.CarouselFilter.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.CarouselFilter"
}

### gui.filters.battle_pass_carousel_filter.CarouselFilter.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.CarouselFilter"
}

### gui.filters.battle_pass_carousel_filter.CarouselFilter.switch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.CarouselFilter"
}

### gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_setCanInstallAttachmentsCriteria", 
    "_setOwn3DStyleCriteria", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.RoleCriteriesGroup"
  ]
}

### gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup._setCanInstallAttachmentsCriteria

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup"
}

### gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup._setOwn3DStyleCriteria

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup"
}

### gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup.update

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup"
}

### gui.filters.battle_pass_carousel_filter.EventCriteriesGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isApplicableFor", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CriteriesGroup"
  ]
}

### gui.filters.battle_pass_carousel_filter.EventCriteriesGroup.isApplicableFor

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.EventCriteriesGroup"
}

### gui.filters.battle_pass_carousel_filter.EventCriteriesGroup.update

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.EventCriteriesGroup"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 114, 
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

### gui.filters.battle_pass_carousel_filter.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.IBattlePassController"
}

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

### gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.filters.battle_pass_carousel_filter.REQ_CRITERIA"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter.load (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter.save (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter — INHERITS → gui.filters.carousel_filter.CarouselFilter (Runtime class __bases__)
- gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup._BattlePassCriteriesGroup__addGeneralBattlePassCriteria (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup._BattlePassCriteriesGroup__isCommonProgression (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup.update (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup — INHERITS → gui.filters.carousel_filter.CustomizationCriteriesGroup (Runtime class __bases__)
- gui.filters.battle_pass_carousel_filter.BattlePassFilterConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.filters.battle_pass_carousel_filter.CarouselFilter — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.CarouselFilter._CarouselFilter__getCurrentVehicleClasses (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.CarouselFilter — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.CarouselFilter._CarouselFilter__resetRoles (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.CarouselFilter — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.CarouselFilter._getFromServerStorage (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.CarouselFilter — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.CarouselFilter._saveToServer (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.CarouselFilter — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.CarouselFilter._setCriteriaGroups (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.CarouselFilter — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.CarouselFilter.load (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.CarouselFilter — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.CarouselFilter.save (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.CarouselFilter — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.CarouselFilter.switch (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.CarouselFilter — INHERITS → gui.filters.carousel_filter._CarouselFilter (Runtime class __bases__)
- gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup._setCanInstallAttachmentsCriteria (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup._setOwn3DStyleCriteria (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup.update (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.CustomizationCriteriesGroup — INHERITS → gui.filters.carousel_filter.RoleCriteriesGroup (Runtime class __bases__)
- gui.filters.battle_pass_carousel_filter.EventCriteriesGroup — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.EventCriteriesGroup.isApplicableFor (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.EventCriteriesGroup — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.EventCriteriesGroup.update (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.EventCriteriesGroup — INHERITS → gui.filters.carousel_filter.CriteriesGroup (Runtime class __bases__)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getState (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isActive (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isBought (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isPaused (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isVisible (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA — DECLARES_METHOD → gui.filters.battle_pass_carousel_filter.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.filters.battle_pass_carousel_filter.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.filters.battle_pass_carousel_filter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:37Z | runtime_introspection | Read-only REPL inventory: 139 symbols and 133 relationships.
