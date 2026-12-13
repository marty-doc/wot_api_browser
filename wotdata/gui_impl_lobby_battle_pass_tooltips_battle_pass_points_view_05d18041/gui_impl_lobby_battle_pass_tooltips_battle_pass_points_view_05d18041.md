# gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view runtime API

- Module: gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:12Z
- Symbols: 178
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BattlePassPointsTooltip", 
    "BattlePassPointsViewModel", 
    "IBattlePassController", 
    "IItemsCache", 
    "R", 
    "RewardPointsModel", 
    "VehicleItemModel", 
    "ViewImpl", 
    "ViewSettings", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getWotPlusBattlePassTier", 
    "getWotPlusPerBattlePoints", 
    "isValidWotPlusTier", 
    "logging"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_BattlePassPointsTooltip__battlePassController", 
    "_BattlePassPointsTooltip__itemsCache", 
    "_BattlePassPointsTooltip__setPointsInfo", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip._BattlePassPointsTooltip__setPointsInfo

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIsWotPlusShown", 
    "getRewardPointsType", 
    "getVehiclesListType", 
    "rewardPoints", 
    "setIsWotPlusShown", 
    "vehiclesList"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel.getIsWotPlusShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel.getRewardPointsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel.getVehiclesListType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel.rewardPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel.setIsWotPlusShown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel.vehiclesList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController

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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.getExternalPointsLose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.getExternalPointsWin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.getIsSpecial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.getPointsLose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.getPointsWin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.getTopCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.setExternalPointsLose

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.setExternalPointsWin

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.setIsSpecial

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.setPointsLose

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.setPointsWin

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.setTopCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getIsElite", 
    "getTextResource", 
    "getVehicleBonus", 
    "getVehicleLevel", 
    "getVehicleName", 
    "getVehicleTop", 
    "getVehicleType", 
    "setIsElite", 
    "setTextResource", 
    "setVehicleBonus", 
    "setVehicleLevel", 
    "setVehicleName", 
    "setVehicleTop", 
    "setVehicleType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getIsElite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getTextResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getVehicleBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getVehicleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getVehicleTop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setIsElite

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setTextResource

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setVehicleBonus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setVehicleLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setVehicleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setVehicleTop

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view._logger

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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.getWotPlusBattlePassTier

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.getWotPlusPerBattlePoints

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.isValidWotPlusTier

- Kind: function
- Signature: (tierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip._BattlePassPointsTooltip__setPointsInfo (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel.getIsWotPlusShown (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel.getRewardPointsType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel.getVehiclesListType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel.setIsWotPlusShown (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel.rewardPoints (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel.vehiclesList (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.BattlePassPointsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.getExternalPointsLose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.getExternalPointsWin (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.getIsSpecial (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.getPointsLose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.getPointsWin (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.getTopCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.setExternalPointsLose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.setExternalPointsWin (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.setIsSpecial (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.setPointsLose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.setPointsWin (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel.setTopCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.RewardPointsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getIsElite (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getTextResource (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getVehicleBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getVehicleLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getVehicleName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getVehicleTop (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setIsElite (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setTextResource (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setVehicleBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setVehicleLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setVehicleName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setVehicleTop (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel.setVehicleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.VehicleItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_points_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:54:02Z | runtime_introspection | Read-only REPL inventory: 178 symbols and 178 relationships.
