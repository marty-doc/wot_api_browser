# gui.impl.lobby.battle_pass.battle_pass_wot_plus runtime API

- Module: gui.impl.lobby.battle_pass.battle_pass_wot_plus
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:53:59Z
- Symbols: 158
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_pass.battle_pass_wot_plus

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "IBattlePassController", 
    "ISteamCompletionController", 
    "IWotPlusController", 
    "WotPlusTier", 
    "_MAX_INT", 
    "absolute_import", 
    "extractMinValueFromRange", 
    "getCurrentModelTierSettings", 
    "getMergedWotPlusPointsList", 
    "getWotPlusBattlePassTier", 
    "getWotPlusPerBattlePoints", 
    "isValidWotPlusTier", 
    "isWotPlusBattlePassAvailableForAnyTier", 
    "replace_none_kwargs", 
    "sys", 
    "typing"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController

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

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "isAddEmailOverlayShown", 
    "isConfirmEmailOverlayAllowed", 
    "isLockNotificationManagerNeeded", 
    "isSteamAccount", 
    "setAddEmailOverlayShown", 
    "setConfirmEmailOverlayAllowed"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController.isAddEmailOverlayShown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController.isConfirmEmailOverlayAllowed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController.isLockNotificationManagerNeeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController.isSteamAccount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController.setAddEmailOverlayShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController.setConfirmEmailOverlayAllowed

- Kind: method
- Signature: (self, isAllowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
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

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController"
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.WotPlusTier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CORE", 
    "NONE", 
    "PRO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.extractMinValueFromRange

- Kind: function
- Signature: (fromIndex, toIndex, targetList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.getCurrentModelTierSettings

- Kind: function
- Signature: (tierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.getMergedWotPlusPointsList

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.getWotPlusBattlePassTier

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.getWotPlusPerBattlePoints

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.isValidWotPlusTier

- Kind: function
- Signature: (tierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.isWotPlusBattlePassAvailableForAnyTier

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.battle_pass_wot_plus.replace_none_kwargs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController.setAddEmailOverlayShown (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController.setConfirmEmailOverlayAllowed (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController.isAddEmailOverlayShown (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController.isConfirmEmailOverlayAllowed (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController.isLockNotificationManagerNeeded (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController.isSteamAccount (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.ISteamCompletionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.WotPlusTier — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus.replace_none_kwargs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus — IMPORTS → sys (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.battle_pass_wot_plus — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:53:59Z | runtime_introspection | Read-only REPL inventory: 158 symbols and 152 relationships.
