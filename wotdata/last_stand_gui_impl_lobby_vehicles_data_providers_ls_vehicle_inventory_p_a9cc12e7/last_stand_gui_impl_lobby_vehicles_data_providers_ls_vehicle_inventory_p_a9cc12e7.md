# last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter runtime API

- Module: last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:20Z
- Symbols: 281
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "ActionsFactory", 
    "BigWorld", 
    "CACHE_SYNC_REASON", 
    "IBattlePassController", 
    "IGlobalListener", 
    "IItemsCache", 
    "ILSController", 
    "ILSVehicleSelectionController", 
    "ILobbyContext", 
    "LSVehicleCarouselTooltipView", 
    "LSVehicleInventoryPresenter", 
    "PARTNERSHIP_TOKEN_NAME", 
    "R", 
    "REQ_CRITERIA", 
    "ROSTER_EXPIRATION_TOKEN_NAME", 
    "STORAGE_CONSTANTS", 
    "TelecomRentals", 
    "VehiclesInventoryModel", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "event_dispatcher", 
    "g_currentVehicle", 
    "getSupportedCurrentArenaBonusType", 
    "prbEntityProperty", 
    "typing", 
    "viewvalues"
  ]
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController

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

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache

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

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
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

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "activate", 
    "deactivate", 
    "selectModeVehicle", 
    "selectVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController.selectModeVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController.selectVehicle

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleCarouselTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getVehicleStatus"
  ], 
  "bases": [
    "gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView"
  ]
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleCarouselTooltipView._getVehicleStatus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleCarouselTooltipView"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_LSVehicleInventoryPresenter__battlePass", 
    "_LSVehicleInventoryPresenter__getCurrentArenaBonusType", 
    "_LSVehicleInventoryPresenter__getTelecomRentStatus", 
    "_LSVehicleInventoryPresenter__isTelecomRentalsEnabled", 
    "_LSVehicleInventoryPresenter__lobbyContext", 
    "_LSVehicleInventoryPresenter__onBattlePassSettingsChanged", 
    "_LSVehicleInventoryPresenter__onBuySlot", 
    "_LSVehicleInventoryPresenter__onCacheResync", 
    "_LSVehicleInventoryPresenter__onGoBuyVehicle", 
    "_LSVehicleInventoryPresenter__onGoRecoverVehicle", 
    "_LSVehicleInventoryPresenter__onSelectVehicle", 
    "_LSVehicleInventoryPresenter__onTelecomPendingRentChanged", 
    "_LSVehicleInventoryPresenter__onTokensUpdated", 
    "_LSVehicleInventoryPresenter__onVehicleChanged", 
    "_LSVehicleInventoryPresenter__prbEntity", 
    "_LSVehicleInventoryPresenter__updateModel", 
    "_LSVehicleInventoryPresenter__updateSelectedModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_getIsBpEntityValid", 
    "_itemsCache", 
    "_lsCtrl", 
    "_lsVehicleCtrl", 
    "_onLoading", 
    "createToolTipContent", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__getCurrentArenaBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__getTelecomRentStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__isTelecomRentalsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onBattlePassSettingsChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onBuySlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onGoBuyVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onGoRecoverVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onSelectVehicle

- Kind: method
- Signature: (self, vehId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onTelecomPendingRentChanged

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onTokensUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__updateSelectedModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._getIsBpEntityValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter.onPrbEntitySwitched

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.PARTNERSHIP_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA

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

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ROSTER_EXPIRATION_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.STORAGE_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "BLUEPRINTS", 
    "BLUEPRINTS_VIEW", 
    "CUSTOMIZATION", 
    "CUSTOMIZATION_VIEW", 
    "FOR_SELL", 
    "FOR_SELL_VIEW", 
    "INVENTORY_TAB_ALL", 
    "INVENTORY_TAB_CONSUMABLE", 
    "INVENTORY_TAB_CREW_BOOKS", 
    "INVENTORY_TAB_EQUIPMENT", 
    "INVENTORY_TAB_MODULES", 
    "INVENTORY_TAB_SHELLS", 
    "IN_HANGAR", 
    "IN_HANGAR_ALL_VEHICLES_TAB", 
    "IN_HANGAR_RENT_VEHICLES_TAB", 
    "IN_HANGAR_RESTORE_VEHICLES_TAB", 
    "IN_HANGAR_VIEW", 
    "OFFERS", 
    "OFFERS_VIEW", 
    "PERSONAL_RESERVES", 
    "PERSONAL_RESERVES_VIEW", 
    "SESSION_TIMEOUT", 
    "STORAGE", 
    "STORAGE_CONSUMABLES_TAB", 
    "STORAGE_CREW_BOOKS_TAB", 
    "STORAGE_DEVICES_TAB", 
    "STORAGE_MODULES_TAB", 
    "STORAGE_REGULAR_ITEMS_TAB", 
    "STORAGE_SHELLS_TAB", 
    "STORAGE_VIEW", 
    "VEHICLES_TAB_ALL", 
    "VEHICLES_TAB_RENT", 
    "VEHICLES_TAB_RESTORE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_lobbyContext", 
    "_onCmdResponseReceived", 
    "getAvailableRentCount", 
    "getRentsPending", 
    "getRosterExpirationTime", 
    "getTotalRentCount", 
    "hasPartnership", 
    "isActive", 
    "isBlocked", 
    "itemsCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "resetRentsPending", 
    "setAccount", 
    "setRentPending", 
    "setRentalTokensDev", 
    "simulateRentTank", 
    "synchronize", 
    "togglePartnership"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals._onCmdResponseReceived

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.getAvailableRentCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.getRentsPending

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.getRosterExpirationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.getTotalRentCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.hasPartnership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.isBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.resetRentsPending

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.setRentPending

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.setRentalTokensDev

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.simulateRentTank

- Kind: method
- Signature: (self, tankId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.togglePartnership

- Kind: method
- Signature: (self, partnershipState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "NO_VEHICLE_ID", 
    "PAUSED", 
    "PENDING", 
    "READY_TO_SELECT", 
    "_initialize", 
    "getBpEntityValid", 
    "getBpStatus", 
    "getCurrentVehicleIntCD", 
    "getCurrentVehicleInventoryId", 
    "getDefaultSlotPrice", 
    "getFreeSlotsCount", 
    "getHasDiscont", 
    "getRecoverableVehicleCount", 
    "getSlotPrice", 
    "getSlotPriceCurrency", 
    "getTelecomRentStatus", 
    "onBuySlot", 
    "onGoBuyVehicle", 
    "onGoRecoverVehicle", 
    "onSelect", 
    "onSelectTelecomRentalVehicle", 
    "setBpEntityValid", 
    "setBpStatus", 
    "setCurrentVehicleIntCD", 
    "setCurrentVehicleInventoryId", 
    "setDefaultSlotPrice", 
    "setFreeSlotsCount", 
    "setHasDiscont", 
    "setRecoverableVehicleCount", 
    "setSlotPrice", 
    "setSlotPriceCurrency", 
    "setTelecomRentStatus"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getBpEntityValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getBpStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getCurrentVehicleIntCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getCurrentVehicleInventoryId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getDefaultSlotPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getFreeSlotsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getHasDiscont

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getRecoverableVehicleCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getSlotPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getSlotPriceCurrency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getTelecomRentStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setBpEntityValid

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setBpStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setCurrentVehicleIntCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setCurrentVehicleInventoryId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setDefaultSlotPrice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setFreeSlotsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setHasDiscont

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setRecoverableVehicleCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setSlotPrice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setSlotPriceCurrency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setTelecomRentStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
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

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.g_currentVehicle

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

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.getSupportedCurrentArenaBonusType

- Kind: function
- Signature: (queueType=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.prbEntityProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.activateChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterState (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getFreePoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getLevelPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getLevelProgression (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getRewardLogic (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getRewardTypes (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSeasonID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSeasonNum (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSingleAward (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getState (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getStylesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.hasExtra (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isBought (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isChapterActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isChapterExists (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isExtraChapter (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isFinalLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isHoliday (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isPaused (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isRareLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isValidBattleType (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.takeAllRewards (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.update (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.items (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController.activate (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController.deactivate (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController.selectModeVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController.selectVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILSVehicleSelectionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getBattlesCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getCredentials (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getGuiCtx (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getPeripheryName (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getRegionCode (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.getServerSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.isAccountComplete (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.setAccountComplete (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.setCredentials (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.setServerSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.update (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.collectUiStats (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleCarouselTooltipView — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleCarouselTooltipView._getVehicleStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleCarouselTooltipView — INHERITS → gui.impl.lobby.tooltips.carousel_vehicle_tooltip.CarouselVehicleTooltipView (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__getCurrentArenaBonusType (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__getTelecomRentStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__isTelecomRentalsEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onBattlePassSettingsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onBuySlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onCacheResync (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onGoBuyVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onGoRecoverVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onSelectVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onTelecomPendingRentChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onTokensUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__onVehicleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__updateModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__updateSelectedModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._getCallbacks (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._getIsBpEntityValid (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter._LSVehicleInventoryPresenter__prbEntity (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.LSVehicleInventoryPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.STORAGE_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals._onCmdResponseReceived (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.getAvailableRentCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.getRentsPending (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.getRosterExpirationTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.getTotalRentCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.hasPartnership (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.isActive (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.isBlocked (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.onAccountBecomeNonPlayer (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.resetRentsPending (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.setAccount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.setRentPending (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.setRentalTokensDev (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.simulateRentTank (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.synchronize (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals.togglePartnership (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.TelecomRentals — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getBpEntityValid (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getBpStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getCurrentVehicleIntCD (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getCurrentVehicleInventoryId (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getDefaultSlotPrice (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getFreeSlotsCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getHasDiscont (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getRecoverableVehicleCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getSlotPrice (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getSlotPriceCurrency (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.getTelecomRentStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setBpEntityValid (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setBpStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setCurrentVehicleIntCD (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setCurrentVehicleInventoryId (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setDefaultSlotPrice (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setFreeSlotsCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setHasDiscont (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setRecoverableVehicleCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setSlotPrice (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setSlotPriceCurrency (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel.setTelecomRentStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.VehiclesInventoryModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._constructChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._getChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._getRoot (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._initChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._registerChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._setChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent.prepare (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent.dependencies (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent.dependents (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter.prbEntityProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicle_inventory_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:20Z | runtime_introspection | Read-only REPL inventory: 281 symbols and 286 relationships.
