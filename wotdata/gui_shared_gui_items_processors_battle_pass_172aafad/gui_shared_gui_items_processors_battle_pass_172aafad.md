# gui.shared.gui_items.processors.battle_pass runtime API

- Module: gui.shared.gui_items.processors.battle_pass
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:14Z
- Symbols: 160
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.processors.battle_pass

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BattlePassActivateChapterProcessor", 
    "BigWorld", 
    "BuyBattlePass", 
    "BuyBattlePassLevels", 
    "BuyBattlePassWithLevels", 
    "IBattlePassController", 
    "MessageConfirmator", 
    "NotificationPriorityLevel", 
    "Processor", 
    "R", 
    "SM_TYPE", 
    "SyncValidator", 
    "SystemMessages", 
    "Waiting", 
    "_BattlePassActivateChapterConfirmator", 
    "_BattlePassActivateChapterValidator", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "event_dispatcher", 
    "logging", 
    "makeError", 
    "partial", 
    "plugins", 
    "text_styles"
  ]
}

### gui.shared.gui_items.processors.battle_pass.BattlePassActivateChapterProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BattlePassActivateChapterProcessor__WAITING_TEXT", 
    "_BattlePassActivateChapterProcessor__battlePassController", 
    "_BattlePassActivateChapterProcessor__pushSuccessMessage", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.battle_pass.BattlePassActivateChapterProcessor._BattlePassActivateChapterProcessor__pushSuccessMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.BattlePassActivateChapterProcessor"
}

### gui.shared.gui_items.processors.battle_pass.BattlePassActivateChapterProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.BattlePassActivateChapterProcessor"
}

### gui.shared.gui_items.processors.battle_pass.BattlePassActivateChapterProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.BattlePassActivateChapterProcessor"
}

### gui.shared.gui_items.processors.battle_pass.BattlePassActivateChapterProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.BattlePassActivateChapterProcessor"
}

### gui.shared.gui_items.processors.battle_pass.BuyBattlePass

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

### gui.shared.gui_items.processors.battle_pass.BuyBattlePass._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.BuyBattlePass"
}

### gui.shared.gui_items.processors.battle_pass.BuyBattlePass._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.BuyBattlePass"
}

### gui.shared.gui_items.processors.battle_pass.BuyBattlePassLevels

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

### gui.shared.gui_items.processors.battle_pass.BuyBattlePassLevels._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.BuyBattlePassLevels"
}

### gui.shared.gui_items.processors.battle_pass.BuyBattlePassLevels._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.BuyBattlePassLevels"
}

### gui.shared.gui_items.processors.battle_pass.BuyBattlePassWithLevels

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

### gui.shared.gui_items.processors.battle_pass.BuyBattlePassWithLevels._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.BuyBattlePassWithLevels"
}

### gui.shared.gui_items.processors.battle_pass.BuyBattlePassWithLevels._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.BuyBattlePassWithLevels"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController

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

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.IBattlePassController"
}

### gui.shared.gui_items.processors.battle_pass.MessageConfirmator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_makeMeta"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator"
  ]
}

### gui.shared.gui_items.processors.battle_pass.MessageConfirmator._makeMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.MessageConfirmator"
}

### gui.shared.gui_items.processors.battle_pass.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.processors.battle_pass.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.NotificationPriorityLevel"
}

### gui.shared.gui_items.processors.battle_pass.Processor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.processors.battle_pass.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Processor"
}

### gui.shared.gui_items.processors.battle_pass.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Processor"
}

### gui.shared.gui_items.processors.battle_pass.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Processor"
}

### gui.shared.gui_items.processors.battle_pass.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Processor"
}

### gui.shared.gui_items.processors.battle_pass.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Processor"
}

### gui.shared.gui_items.processors.battle_pass.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Processor"
}

### gui.shared.gui_items.processors.battle_pass.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Processor"
}

### gui.shared.gui_items.processors.battle_pass.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Processor"
}

### gui.shared.gui_items.processors.battle_pass.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Processor"
}

### gui.shared.gui_items.processors.battle_pass.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Processor"
}

### gui.shared.gui_items.processors.battle_pass.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Processor"
}

### gui.shared.gui_items.processors.battle_pass.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Processor"
}

### gui.shared.gui_items.processors.battle_pass.SyncValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_validate", 
    "validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.ProcessorPlugin"
  ]
}

### gui.shared.gui_items.processors.battle_pass.SyncValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.SyncValidator"
}

### gui.shared.gui_items.processors.battle_pass.SyncValidator.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.SyncValidator"
}

### gui.shared.gui_items.processors.battle_pass.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.processors.battle_pass.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Waiting"
}

### gui.shared.gui_items.processors.battle_pass.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Waiting"
}

### gui.shared.gui_items.processors.battle_pass.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Waiting"
}

### gui.shared.gui_items.processors.battle_pass.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Waiting"
}

### gui.shared.gui_items.processors.battle_pass.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Waiting"
}

### gui.shared.gui_items.processors.battle_pass.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Waiting"
}

### gui.shared.gui_items.processors.battle_pass.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Waiting"
}

### gui.shared.gui_items.processors.battle_pass.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Waiting"
}

### gui.shared.gui_items.processors.battle_pass.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Waiting"
}

### gui.shared.gui_items.processors.battle_pass.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Waiting"
}

### gui.shared.gui_items.processors.battle_pass.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Waiting"
}

### gui.shared.gui_items.processors.battle_pass.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Waiting"
}

### gui.shared.gui_items.processors.battle_pass.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Waiting"
}

### gui.shared.gui_items.processors.battle_pass.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Waiting"
}

### gui.shared.gui_items.processors.battle_pass.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Waiting"
}

### gui.shared.gui_items.processors.battle_pass.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass.Waiting"
}

### gui.shared.gui_items.processors.battle_pass._BattlePassActivateChapterConfirmator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_gfMakeMeta"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.MessageConfirmator"
  ]
}

### gui.shared.gui_items.processors.battle_pass._BattlePassActivateChapterConfirmator._gfMakeMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass._BattlePassActivateChapterConfirmator"
}

### gui.shared.gui_items.processors.battle_pass._BattlePassActivateChapterValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattlePassActivateChapterValidator__battlePassController", 
    "_BattlePassActivateChapterValidator__isValid", 
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

### gui.shared.gui_items.processors.battle_pass._BattlePassActivateChapterValidator._BattlePassActivateChapterValidator__isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass._BattlePassActivateChapterValidator"
}

### gui.shared.gui_items.processors.battle_pass._BattlePassActivateChapterValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.battle_pass._BattlePassActivateChapterValidator"
}

### gui.shared.gui_items.processors.battle_pass._logger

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

### gui.shared.gui_items.processors.battle_pass.makeError

- Kind: function
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.processors.battle_pass.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.gui_items.processors.battle_pass.BattlePassActivateChapterProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.BattlePassActivateChapterProcessor._BattlePassActivateChapterProcessor__pushSuccessMessage (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.BattlePassActivateChapterProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.BattlePassActivateChapterProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.BattlePassActivateChapterProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.BattlePassActivateChapterProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.BattlePassActivateChapterProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.BattlePassActivateChapterProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.BattlePassActivateChapterProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.battle_pass.BuyBattlePassLevels — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.BuyBattlePassLevels._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.BuyBattlePassLevels — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.BuyBattlePassLevels._request (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.BuyBattlePassLevels — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.battle_pass.BuyBattlePassWithLevels — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.BuyBattlePassWithLevels._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.BuyBattlePassWithLevels — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.BuyBattlePassWithLevels._request (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.BuyBattlePassWithLevels — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.battle_pass.BuyBattlePass — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.BuyBattlePass._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.BuyBattlePass — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.BuyBattlePass._request (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.BuyBattlePass — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getState (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isActive (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isBought (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isPaused (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isVisible (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.processors.battle_pass.MessageConfirmator — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.MessageConfirmator._makeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.MessageConfirmator — INHERITS → gui.shared.gui_items.processors.plugins.I18nMessageAbstractConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.battle_pass.NotificationPriorityLevel — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.battle_pass.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Processor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.battle_pass.SyncValidator — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.SyncValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.SyncValidator — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.SyncValidator.validate (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.SyncValidator — INHERITS → gui.shared.gui_items.processors.plugins.ProcessorPlugin (Runtime class __bases__)
- gui.shared.gui_items.processors.battle_pass.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Waiting.cancelCallback (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Waiting.close (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Waiting.getWaiting (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Waiting.getWaitingView (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Waiting.hide (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Waiting.isOpened (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Waiting.isResumeLocked (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Waiting.isSuspended (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Waiting.isVisible (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Waiting.resume (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Waiting.rollback (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Waiting.show (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Waiting.snapshort (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Waiting — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass.Waiting.suspend (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.battle_pass._BattlePassActivateChapterConfirmator — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass._BattlePassActivateChapterConfirmator._gfMakeMeta (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass._BattlePassActivateChapterConfirmator — INHERITS → gui.shared.gui_items.processors.plugins.MessageConfirmator (Runtime class __bases__)
- gui.shared.gui_items.processors.battle_pass._BattlePassActivateChapterValidator — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass._BattlePassActivateChapterValidator._BattlePassActivateChapterValidator__isValid (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass._BattlePassActivateChapterValidator — DECLARES_METHOD → gui.shared.gui_items.processors.battle_pass._BattlePassActivateChapterValidator._validate (Runtime class dictionary)
- gui.shared.gui_items.processors.battle_pass._BattlePassActivateChapterValidator — INHERITS → gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.shared.gui_items.processors.battle_pass.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.battle_pass — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.processors.battle_pass — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.gui_items.processors.battle_pass — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.shared.gui_items.processors.battle_pass — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.processors.battle_pass — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.shared.gui_items.processors.battle_pass — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.gui_items.processors.battle_pass — IMPORTS → gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- gui.shared.gui_items.processors.battle_pass — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.processors.battle_pass — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:14Z | runtime_introspection | Read-only REPL inventory: 160 symbols and 166 relationships.
