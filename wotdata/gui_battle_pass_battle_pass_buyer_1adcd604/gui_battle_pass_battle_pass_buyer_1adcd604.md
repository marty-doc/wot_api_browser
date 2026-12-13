# gui.battle_pass.battle_pass_buyer runtime API

- Module: gui.battle_pass.battle_pass_buyer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:29Z
- Symbols: 141
- Resources: 0

## Runtime symbols

### gui.battle_pass.battle_pass_buyer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "BattlePassBuyer", 
    "BuyBattlePass", 
    "BuyBattlePassLevels", 
    "BuyBattlePassWithLevels", 
    "ChapterState", 
    "Currency", 
    "IBattlePassController", 
    "IItemsCache", 
    "ISoundEventChecker", 
    "SystemMessages", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "decorators", 
    "dependency", 
    "first", 
    "logging", 
    "showBuyGoldForBattlePass", 
    "showBuyGoldForBattlePassLevels", 
    "showExchangeXPWindow", 
    "viewitems"
  ]
}

### gui.battle_pass.battle_pass_buyer.BattlePassBuyer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattlePassBuyer__battlePass", 
    "_BattlePassBuyer__buyBattlePass", 
    "_BattlePassBuyer__buyBattlePassLevels", 
    "_BattlePassBuyer__buyBattlePassWithLevels", 
    "_BattlePassBuyer__itemsCache", 
    "_BattlePassBuyer__soundEventChecker", 
    "buyBP", 
    "buyBPWithLevels", 
    "buyLevels"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.battle_pass_buyer.BattlePassBuyer._BattlePassBuyer__buyBattlePass

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.BattlePassBuyer"
}

### gui.battle_pass.battle_pass_buyer.BattlePassBuyer._BattlePassBuyer__buyBattlePassLevels

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.BattlePassBuyer"
}

### gui.battle_pass.battle_pass_buyer.BattlePassBuyer._BattlePassBuyer__buyBattlePassWithLevels

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.BattlePassBuyer"
}

### gui.battle_pass.battle_pass_buyer.BattlePassBuyer.buyBP

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.BattlePassBuyer"
}

### gui.battle_pass.battle_pass_buyer.BattlePassBuyer.buyBPWithLevels

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.BattlePassBuyer"
}

### gui.battle_pass.battle_pass_buyer.BattlePassBuyer.buyLevels

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.BattlePassBuyer"
}

### gui.battle_pass.battle_pass_buyer.BuyBattlePass

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BuyBattlePass__battlePass", 
    "_errorHandler", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.battle_pass.battle_pass_buyer.BuyBattlePass._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.BuyBattlePass"
}

### gui.battle_pass.battle_pass_buyer.BuyBattlePass._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.BuyBattlePass"
}

### gui.battle_pass.battle_pass_buyer.BuyBattlePassLevels

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.battle_pass.battle_pass_buyer.BuyBattlePassLevels._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.BuyBattlePassLevels"
}

### gui.battle_pass.battle_pass_buyer.BuyBattlePassLevels._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.BuyBattlePassLevels"
}

### gui.battle_pass.battle_pass_buyer.BuyBattlePassWithLevels

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BuyBattlePassWithLevels__battlePass", 
    "_errorHandler", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.battle_pass.battle_pass_buyer.BuyBattlePassWithLevels._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.BuyBattlePassWithLevels"
}

### gui.battle_pass.battle_pass_buyer.BuyBattlePassWithLevels._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.BuyBattlePassWithLevels"
}

### gui.battle_pass.battle_pass_buyer.ChapterState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ACTIVE", 
    "COMPLETED", 
    "NOT_STARTED", 
    "PAUSED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.battle_pass.battle_pass_buyer.Currency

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

### gui.battle_pass.battle_pass_buyer.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.Currency"
}

### gui.battle_pass.battle_pass_buyer.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.Currency"
}

### gui.battle_pass.battle_pass_buyer.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.Currency"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController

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

### gui.battle_pass.battle_pass_buyer.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IBattlePassController"
}

### gui.battle_pass.battle_pass_buyer.IItemsCache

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

### gui.battle_pass.battle_pass_buyer.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_buyer.IItemsCache"
}

### gui.battle_pass.battle_pass_buyer.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IItemsCache"
}

### gui.battle_pass.battle_pass_buyer.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IItemsCache"
}

### gui.battle_pass.battle_pass_buyer.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_buyer.IItemsCache"
}

### gui.battle_pass.battle_pass_buyer.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IItemsCache"
}

### gui.battle_pass.battle_pass_buyer.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.IItemsCache"
}

### gui.battle_pass.battle_pass_buyer.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_buyer.IItemsCache"
}

### gui.battle_pass.battle_pass_buyer.ISoundEventChecker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "lockPlayingSounds", 
    "unlockPlayingSounds"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.battle_pass.battle_pass_buyer.ISoundEventChecker.lockPlayingSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.ISoundEventChecker"
}

### gui.battle_pass.battle_pass_buyer.ISoundEventChecker.unlockPlayingSounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_buyer.ISoundEventChecker"
}

### gui.battle_pass.battle_pass_buyer._logger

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

### gui.battle_pass.battle_pass_buyer.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_buyer.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_buyer.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_buyer.showBuyGoldForBattlePass

- Kind: function
- Signature: (fullPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_buyer.showBuyGoldForBattlePassLevels

- Kind: function
- Signature: (fullPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_buyer.showExchangeXPWindow

- Kind: function
- Signature: (needXP=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_buyer.viewitems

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

- gui.battle_pass.battle_pass_buyer.BattlePassBuyer — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.BattlePassBuyer._BattlePassBuyer__buyBattlePass (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.BattlePassBuyer — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.BattlePassBuyer._BattlePassBuyer__buyBattlePassLevels (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.BattlePassBuyer — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.BattlePassBuyer._BattlePassBuyer__buyBattlePassWithLevels (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.BattlePassBuyer — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.BattlePassBuyer.buyBP (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.BattlePassBuyer — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.BattlePassBuyer.buyBPWithLevels (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.BattlePassBuyer — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.BattlePassBuyer.buyLevels (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.BattlePassBuyer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_buyer.BuyBattlePassLevels — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.BuyBattlePassLevels._errorHandler (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.BuyBattlePassLevels — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.BuyBattlePassLevels._request (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.BuyBattlePassLevels — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.battle_pass.battle_pass_buyer.BuyBattlePassWithLevels — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.BuyBattlePassWithLevels._errorHandler (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.BuyBattlePassWithLevels — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.BuyBattlePassWithLevels._request (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.BuyBattlePassWithLevels — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.battle_pass.battle_pass_buyer.BuyBattlePass — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.BuyBattlePass._errorHandler (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.BuyBattlePass — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.BuyBattlePass._request (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.BuyBattlePass — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.battle_pass.battle_pass_buyer.ChapterState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_pass.battle_pass_buyer.Currency — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.Currency.convertExternal (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.Currency — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.Currency.currencyExternalName (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.Currency — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.Currency.currencyInternalName (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getState (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isActive (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isBought (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isPaused (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isVisible (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_pass.battle_pass_buyer.IItemsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IItemsCache.fini (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IItemsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IItemsCache.init (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IItemsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IItemsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.IItemsCache.update (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.IItemsCache — DECLARES_PROPERTY → gui.battle_pass.battle_pass_buyer.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_pass.battle_pass_buyer.IItemsCache — DECLARES_PROPERTY → gui.battle_pass.battle_pass_buyer.IItemsCache.items (Runtime property descriptor)
- gui.battle_pass.battle_pass_buyer.IItemsCache — DECLARES_PROPERTY → gui.battle_pass.battle_pass_buyer.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_pass.battle_pass_buyer.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_pass.battle_pass_buyer.ISoundEventChecker — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.ISoundEventChecker.lockPlayingSounds (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.ISoundEventChecker — DECLARES_METHOD → gui.battle_pass.battle_pass_buyer.ISoundEventChecker.unlockPlayingSounds (Runtime class dictionary)
- gui.battle_pass.battle_pass_buyer.ISoundEventChecker — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_pass.battle_pass_buyer — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_pass.battle_pass_buyer — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.battle_pass.battle_pass_buyer — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- gui.battle_pass.battle_pass_buyer — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_pass.battle_pass_buyer — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:26Z | runtime_introspection | Read-only REPL inventory: 141 symbols and 137 relationships.
- 2026-12-13T12:19:29Z | runtime_introspection | Read-only REPL inventory: 141 symbols and 137 relationships.
