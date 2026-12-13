# gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying runtime API

- Module: gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:24Z
- Symbols: 262
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "Currency", 
    "IBattlePassController", 
    "ICustomizationService", 
    "IHangarSpace", 
    "IItemsCache", 
    "R", 
    "StyleBuyingPanelModel", 
    "StyleBuyingProcessor", 
    "StyleBuyingStatus", 
    "VehiclePreviewBottomPanelStyleBuying", 
    "VehiclePreviewBottomPanelStyleBuyingMeta", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_StyleBuyingPanelView", 
    "absolute_import", 
    "dependency", 
    "dyn_utils", 
    "g_currentPreviewVehicle", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getCurrency", 
    "getLevel", 
    "getPrice", 
    "getStatus", 
    "getUserCurrency", 
    "onBuy", 
    "setCurrency", 
    "setLevel", 
    "setPrice", 
    "setStatus", 
    "setUserCurrency"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.getCurrency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.getUserCurrency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.setCurrency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.setPrice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.setStatus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.setUserCurrency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_StyleBuyingProcessor__buy", 
    "_StyleBuyingProcessor__itemsCache", 
    "_StyleBuyingProcessor__obtainByDynamicCurrency", 
    "_StyleBuyingProcessor__obtainByOrdinaryCurrency", 
    "buy", 
    "mayObtain", 
    "setBuyParams", 
    "setConfiramtionKey", 
    "setStyle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor._StyleBuyingProcessor__buy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor._StyleBuyingProcessor__obtainByDynamicCurrency

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor._StyleBuyingProcessor__obtainByOrdinaryCurrency

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor.buy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor.mayObtain

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor.setBuyParams

- Kind: method
- Signature: (self, buyParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor.setConfiramtionKey

- Kind: method
- Signature: (self, confirmationKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor.setStyle

- Kind: method
- Signature: (self, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "AVAILABLE", 
    "BPNOTPASSED", 
    "NOTENOUGHMONEY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_makeInjectView", 
    "setBuyParams", 
    "setStyleInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehiclePreviewBottomPanelStyleBuyingMeta.VehiclePreviewBottomPanelStyleBuyingMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying._makeInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying.setBuyParams

- Kind: method
- Signature: (self, buyParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying.setStyleInfo

- Kind: method
- Signature: (self, style, price, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuyingMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewFlags"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_StyleBuyingPanelView__applyStyle", 
    "_StyleBuyingPanelView__battlePass", 
    "_StyleBuyingPanelView__buyingProcessor", 
    "_StyleBuyingPanelView__customizationService", 
    "_StyleBuyingPanelView__dynPrice", 
    "_StyleBuyingPanelView__hangarSpace", 
    "_StyleBuyingPanelView__itemsCache", 
    "_StyleBuyingPanelView__level", 
    "_StyleBuyingPanelView__onBuy", 
    "_StyleBuyingPanelView__onVehicleChangeStarted", 
    "_StyleBuyingPanelView__onVehicleChanged", 
    "_StyleBuyingPanelView__onVehicleLoadFinished", 
    "_StyleBuyingPanelView__onVehicleLoadStarted", 
    "_StyleBuyingPanelView__ordPrice", 
    "_StyleBuyingPanelView__prepareVMData", 
    "_StyleBuyingPanelView__updateVMData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getCallbacks", 
    "_getEvents", 
    "_onLoaded", 
    "setBuyParams", 
    "setStyleInfo", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__applyStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__onBuy

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__onVehicleChangeStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__onVehicleLoadFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__onVehicleLoadStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__prepareVMData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__updateVMData

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView.setBuyParams

- Kind: method
- Signature: (self, buyParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView.setStyleInfo

- Kind: method
- Signature: (self, style, price, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency.convertExternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency.currencyExternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency.currencyInternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isBought (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isPaused (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.inited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.space (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.spaceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.spacePath (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.getLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.getPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.getStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.getUserCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.setCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.setLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.setPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.setStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel.setUserCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingPanelModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor._StyleBuyingProcessor__buy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor._StyleBuyingProcessor__obtainByDynamicCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor._StyleBuyingProcessor__obtainByOrdinaryCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor.buy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor.mayObtain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor.setBuyParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor.setConfiramtionKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor.setStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingProcessor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.StyleBuyingStatus — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuyingMeta — INHERITS → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying.setBuyParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying.setStyleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.VehiclePreviewBottomPanelStyleBuying — INHERITS → gui.Scaleform.daapi.view.meta.VehiclePreviewBottomPanelStyleBuyingMeta.VehiclePreviewBottomPanelStyleBuyingMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewFlags — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewFlags.getViewType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl._finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.createPopOver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.createToolTip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings.flags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings.layoutID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings.model (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings.proxy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__applyStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__onBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__onVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__onVehicleLoadFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__onVehicleLoadStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__prepareVMData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._StyleBuyingPanelView__updateVMData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._getCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView._onLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView.setBuyParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView.setStyleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying._StyleBuyingPanelView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying — IMPORTS → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.dyn_currencies_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_buying — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:24Z | runtime_introspection | Read-only REPL inventory: 262 symbols and 266 relationships.
