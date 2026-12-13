# gui.battle_pass.battle_pass_package runtime API

- Module: gui.battle_pass.battle_pass_package
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:26Z
- Symbols: 261
- Resources: 0

## Runtime symbols

### gui.battle_pass.battle_pass_package

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BattlePassAwardsManager", 
    "BattlePassConsts", 
    "BattlePassPackage", 
    "IBattlePassController", 
    "IEventsCache", 
    "IItemsCache", 
    "MIN_LEVEL", 
    "Money", 
    "PackageAnyLevels", 
    "absolute_import", 
    "dependency", 
    "generatePackage", 
    "typing", 
    "viewvalues"
  ]
}

### gui.battle_pass.battle_pass_package.BattlePassAwardsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattlePassAwardsManager__bonusesLayoutController", 
    "composeBonuses", 
    "getBigIcon", 
    "hideInvisible", 
    "init", 
    "sortBonuses", 
    "uniteTokenBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.battle_pass_package.BattlePassAwardsManager.composeBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassAwardsManager"
}

### gui.battle_pass.battle_pass_package.BattlePassAwardsManager.getBigIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassAwardsManager"
}

### gui.battle_pass.battle_pass_package.BattlePassAwardsManager.hideInvisible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassAwardsManager"
}

### gui.battle_pass.battle_pass_package.BattlePassAwardsManager.init

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassAwardsManager"
}

### gui.battle_pass.battle_pass_package.BattlePassAwardsManager.sortBonuses

- Kind: method
- Signature: (cls, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassAwardsManager"
}

### gui.battle_pass.battle_pass_package.BattlePassAwardsManager.uniteTokenBonuses

- Kind: method
- Signature: (cls, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassAwardsManager"
}

### gui.battle_pass.battle_pass_package.BattlePassConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "FAKE_QUEST_ID", 
    "FREE_MASK", 
    "MINIMAL_CHAPTER_NUMBER", 
    "PAID_MASK", 
    "RARE_REWARD_TAG", 
    "REWARD_BOTH", 
    "REWARD_FREE", 
    "REWARD_PAID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.battle_pass_package.BattlePassPackage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "_BattlePassPackage__TOP_PRIORITY_REWARDS_COUNT", 
    "_BattlePassPackage__battlePass", 
    "_BattlePassPackage__buyWithRemainingLevels", 
    "_BattlePassPackage__chapterID", 
    "_BattlePassPackage__eventsCache", 
    "_BattlePassPackage__getPriceBP", 
    "_BattlePassPackage__getUnreachedLevelsPrice", 
    "_BattlePassPackage__itemsCache", 
    "_BattlePassPackage__seasonID", 
    "_getMaxLevel", 
    "changeWithLevels", 
    "getChapterID", 
    "getChapterState", 
    "getCurrentLevel", 
    "getDynamicLevelsCount", 
    "getExpireTime", 
    "getFutureAwards", 
    "getLevelsCount", 
    "getLevelsRange", 
    "getNowAwards", 
    "getPrice", 
    "getRemainingLevelsCount", 
    "getSeasonID", 
    "getTopPriorityAwards", 
    "hasBattlePass", 
    "isBought", 
    "isExtra", 
    "isHoliday", 
    "isLocked", 
    "isVisible", 
    "isWithLevels", 
    "resetWithLevels", 
    "setLevels"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.battle_pass_package.BattlePassPackage._BattlePassPackage__getPriceBP

- Kind: method
- Signature: (self, battlePassCost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

### gui.battle_pass.battle_pass_package.BattlePassPackage._BattlePassPackage__getUnreachedLevelsPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

### gui.battle_pass.battle_pass_package.BattlePassPackage._getMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

### gui.battle_pass.battle_pass_package.BattlePassPackage.changeWithLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

### gui.battle_pass.battle_pass_package.BattlePassPackage.getChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

### gui.battle_pass.battle_pass_package.BattlePassPackage.getChapterState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

### gui.battle_pass.battle_pass_package.BattlePassPackage.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

### gui.battle_pass.battle_pass_package.BattlePassPackage.getDynamicLevelsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

### gui.battle_pass.battle_pass_package.BattlePassPackage.getExpireTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

### gui.battle_pass.battle_pass_package.BattlePassPackage.getFutureAwards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

### gui.battle_pass.battle_pass_package.BattlePassPackage.getLevelsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

### gui.battle_pass.battle_pass_package.BattlePassPackage.getLevelsRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

### gui.battle_pass.battle_pass_package.BattlePassPackage.getNowAwards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

### gui.battle_pass.battle_pass_package.BattlePassPackage.getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

### gui.battle_pass.battle_pass_package.BattlePassPackage.getRemainingLevelsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

### gui.battle_pass.battle_pass_package.BattlePassPackage.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

### gui.battle_pass.battle_pass_package.BattlePassPackage.getTopPriorityAwards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

### gui.battle_pass.battle_pass_package.BattlePassPackage.hasBattlePass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

### gui.battle_pass.battle_pass_package.BattlePassPackage.isBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

### gui.battle_pass.battle_pass_package.BattlePassPackage.isExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

### gui.battle_pass.battle_pass_package.BattlePassPackage.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

### gui.battle_pass.battle_pass_package.BattlePassPackage.isLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

### gui.battle_pass.battle_pass_package.BattlePassPackage.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

### gui.battle_pass.battle_pass_package.BattlePassPackage.isWithLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

### gui.battle_pass.battle_pass_package.BattlePassPackage.resetWithLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

### gui.battle_pass.battle_pass_package.BattlePassPackage.setLevels

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.BattlePassPackage"
}

### gui.battle_pass.battle_pass_package.IBattlePassController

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

### gui.battle_pass.battle_pass_package.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IBattlePassController"
}

### gui.battle_pass.battle_pass_package.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.battle_pass_package.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.IEventsCache"
}

### gui.battle_pass.battle_pass_package.IItemsCache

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

### gui.battle_pass.battle_pass_package.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.IItemsCache"
}

### gui.battle_pass.battle_pass_package.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IItemsCache"
}

### gui.battle_pass.battle_pass_package.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IItemsCache"
}

### gui.battle_pass.battle_pass_package.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.IItemsCache"
}

### gui.battle_pass.battle_pass_package.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IItemsCache"
}

### gui.battle_pass.battle_pass_package.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.IItemsCache"
}

### gui.battle_pass.battle_pass_package.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.IItemsCache"
}

### gui.battle_pass.battle_pass_package.MIN_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_pass.battle_pass_package.Money

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.battle_pass_package.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.Money"
}

### gui.battle_pass.battle_pass_package.PackageAnyLevels

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_PackageAnyLevels__battlePass", 
    "_PackageAnyLevels__dynamicLevelsCount", 
    "_PackageAnyLevels__itemsCache", 
    "changeWithLevels", 
    "getDynamicLevelsCount", 
    "getFutureAwards", 
    "getLevelsCount", 
    "getLevelsRange", 
    "getNowAwards", 
    "getPrice", 
    "hasBattlePass", 
    "isBought", 
    "isLocked", 
    "isVisible", 
    "isWithLevels", 
    "resetWithLevels", 
    "setLevels"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_package.BattlePassPackage"
  ]
}

### gui.battle_pass.battle_pass_package.PackageAnyLevels.changeWithLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

### gui.battle_pass.battle_pass_package.PackageAnyLevels.getDynamicLevelsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

### gui.battle_pass.battle_pass_package.PackageAnyLevels.getFutureAwards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

### gui.battle_pass.battle_pass_package.PackageAnyLevels.getLevelsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

### gui.battle_pass.battle_pass_package.PackageAnyLevels.getLevelsRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

### gui.battle_pass.battle_pass_package.PackageAnyLevels.getNowAwards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

### gui.battle_pass.battle_pass_package.PackageAnyLevels.getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

### gui.battle_pass.battle_pass_package.PackageAnyLevels.hasBattlePass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

### gui.battle_pass.battle_pass_package.PackageAnyLevels.isBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

### gui.battle_pass.battle_pass_package.PackageAnyLevels.isLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

### gui.battle_pass.battle_pass_package.PackageAnyLevels.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

### gui.battle_pass.battle_pass_package.PackageAnyLevels.isWithLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

### gui.battle_pass.battle_pass_package.PackageAnyLevels.resetWithLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

### gui.battle_pass.battle_pass_package.PackageAnyLevels.setLevels

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_package.PackageAnyLevels"
}

### gui.battle_pass.battle_pass_package.generatePackage

- Kind: function
- Signature: (chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_pass.battle_pass_package.viewvalues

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

- gui.battle_pass.battle_pass_package.BattlePassAwardsManager — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassAwardsManager.composeBonuses (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassAwardsManager — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassAwardsManager.getBigIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassAwardsManager — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassAwardsManager.hideInvisible (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassAwardsManager — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassAwardsManager.init (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassAwardsManager — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassAwardsManager.sortBonuses (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassAwardsManager — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassAwardsManager.uniteTokenBonuses (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassAwardsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_package.BattlePassConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_package.BattlePassPackage — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassPackage._BattlePassPackage__getPriceBP (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassPackage._BattlePassPackage__getUnreachedLevelsPrice (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassPackage._getMaxLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassPackage.changeWithLevels (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassPackage.getChapterID (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassPackage.getChapterState (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassPackage.getCurrentLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassPackage.getDynamicLevelsCount (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassPackage.getExpireTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassPackage.getFutureAwards (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassPackage.getLevelsCount (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassPackage.getLevelsRange (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassPackage.getNowAwards (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassPackage.getPrice (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassPackage.getRemainingLevelsCount (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassPackage.getSeasonID (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassPackage.getTopPriorityAwards (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassPackage.hasBattlePass (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassPackage.isBought (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassPackage.isExtra (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassPackage.isHoliday (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassPackage.isLocked (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassPackage.isVisible (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassPackage.isWithLevels (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassPackage.resetWithLevels (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage — DECLARES_METHOD → gui.battle_pass.battle_pass_package.BattlePassPackage.setLevels (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.BattlePassPackage — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getState (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isActive (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isBought (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isPaused (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isVisible (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.clear (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.fini (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getActions (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getCompensation (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getEvents (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getGroups (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getItemAction (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getQuests (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getRentAction (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.init (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.start (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.stop (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IEventsCache.update (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_PROPERTY → gui.battle_pass.battle_pass_package.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_PROPERTY → gui.battle_pass.battle_pass_package.IEventsCache.isStarted (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_PROPERTY → gui.battle_pass.battle_pass_package.IEventsCache.prefetcher (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_PROPERTY → gui.battle_pass.battle_pass_package.IEventsCache.questsProgress (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.IEventsCache — DECLARES_PROPERTY → gui.battle_pass.battle_pass_package.IEventsCache.waitForSync (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_package.IItemsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IItemsCache.fini (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IItemsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IItemsCache.init (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IItemsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IItemsCache — DECLARES_METHOD → gui.battle_pass.battle_pass_package.IItemsCache.update (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.IItemsCache — DECLARES_PROPERTY → gui.battle_pass.battle_pass_package.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.IItemsCache — DECLARES_PROPERTY → gui.battle_pass.battle_pass_package.IItemsCache.items (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.IItemsCache — DECLARES_PROPERTY → gui.battle_pass.battle_pass_package.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money._Money__convert (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money._copy (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money._setValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.apply (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.copy (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.exchange (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.extractMoneyDict (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.get (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.getCurrency (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.getNegative (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.getPositive (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.getSetCurrencies (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.getShortage (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.getSignValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.hasMoney (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.isCompound (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.isCurrencyDefined (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.isDefined (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.isSet (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.items (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.iterallitems (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.iteritems (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.makeFrom (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.makeMoney (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.replace (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.replaceAll (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.toAbs (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.toDict (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.toDictsList (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.toMoneyTuple (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.toNonNegative (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_METHOD → gui.battle_pass.battle_pass_package.Money.toSignDict (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.Money — DECLARES_PROPERTY → gui.battle_pass.battle_pass_package.Money.bpcoin (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.Money — DECLARES_PROPERTY → gui.battle_pass.battle_pass_package.Money.credits (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.Money — DECLARES_PROPERTY → gui.battle_pass.battle_pass_package.Money.crystal (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.Money — DECLARES_PROPERTY → gui.battle_pass.battle_pass_package.Money.currencies (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.Money — DECLARES_PROPERTY → gui.battle_pass.battle_pass_package.Money.equipCoin (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.Money — DECLARES_PROPERTY → gui.battle_pass.battle_pass_package.Money.eventCoin (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.Money — DECLARES_PROPERTY → gui.battle_pass.battle_pass_package.Money.gold (Runtime property descriptor)
- gui.battle_pass.battle_pass_package.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_package.PackageAnyLevels — DECLARES_METHOD → gui.battle_pass.battle_pass_package.PackageAnyLevels.changeWithLevels (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels — DECLARES_METHOD → gui.battle_pass.battle_pass_package.PackageAnyLevels.getDynamicLevelsCount (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels — DECLARES_METHOD → gui.battle_pass.battle_pass_package.PackageAnyLevels.getFutureAwards (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels — DECLARES_METHOD → gui.battle_pass.battle_pass_package.PackageAnyLevels.getLevelsCount (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels — DECLARES_METHOD → gui.battle_pass.battle_pass_package.PackageAnyLevels.getLevelsRange (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels — DECLARES_METHOD → gui.battle_pass.battle_pass_package.PackageAnyLevels.getNowAwards (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels — DECLARES_METHOD → gui.battle_pass.battle_pass_package.PackageAnyLevels.getPrice (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels — DECLARES_METHOD → gui.battle_pass.battle_pass_package.PackageAnyLevels.hasBattlePass (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels — DECLARES_METHOD → gui.battle_pass.battle_pass_package.PackageAnyLevels.isBought (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels — DECLARES_METHOD → gui.battle_pass.battle_pass_package.PackageAnyLevels.isLocked (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels — DECLARES_METHOD → gui.battle_pass.battle_pass_package.PackageAnyLevels.isVisible (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels — DECLARES_METHOD → gui.battle_pass.battle_pass_package.PackageAnyLevels.isWithLevels (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels — DECLARES_METHOD → gui.battle_pass.battle_pass_package.PackageAnyLevels.resetWithLevels (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels — DECLARES_METHOD → gui.battle_pass.battle_pass_package.PackageAnyLevels.setLevels (Runtime class dictionary)
- gui.battle_pass.battle_pass_package.PackageAnyLevels — INHERITS → gui.battle_pass.battle_pass_package.BattlePassPackage (Runtime class __bases__)
- gui.battle_pass.battle_pass_package — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_pass.battle_pass_package — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:26Z | runtime_introspection | Read-only REPL inventory: 261 symbols and 259 relationships.
