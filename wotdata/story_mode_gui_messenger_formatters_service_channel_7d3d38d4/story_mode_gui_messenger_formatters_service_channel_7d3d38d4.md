# story_mode.gui.messenger.formatters.service_channel runtime API

- Module: story_mode.gui.messenger.formatters.service_channel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:37Z
- Symbols: 292
- Resources: 0

## Runtime symbols

### story_mode.gui.messenger.formatters.service_channel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BattleResultsFormatter", 
    "IBattlePassController", 
    "IBattleResultsService", 
    "ICustomizationService", 
    "IItemsCache", 
    "IStoryModeController", 
    "MessageData", 
    "MissionId", 
    "R", 
    "SCENARIO_RESULT", 
    "ServiceChannelFormatter", 
    "StoryModeAwardFormatter", 
    "StoryModeResultsFormatter", 
    "TimeFormatter", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "g_settings", 
    "getItemTypeID", 
    "getRewardList", 
    "getTasksCount", 
    "getUserName", 
    "time_utils", 
    "vehicles_core", 
    "viewitems", 
    "viewvalues"
  ]
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "_BattleResultsFormatter__BRResultKeys", 
    "_BattleResultsFormatter__FLResultsKeys", 
    "_BattleResultsFormatter__MTResultKeys", 
    "_BattleResultsFormatter__StPatrickKeys", 
    "_BattleResultsFormatter__battleRoyaleController", 
    "_BattleResultsFormatter__battleRoyaleProgressionCtrl", 
    "_BattleResultsFormatter__eventsCache", 
    "_BattleResultsFormatter__getBrProgressionTokenQuestBonus", 
    "_BattleResultsFormatter__getCoinsQuestBonus", 
    "_BattleResultsFormatter__getRestBonusXPFactor", 
    "_BattleResultsFormatter__goldTemplateKey", 
    "_BattleResultsFormatter__lobbyContext", 
    "_BattleResultsFormatter__makeAchievementsAndBadgesStrings", 
    "_BattleResultsFormatter__makeBRCoinString", 
    "_BattleResultsFormatter__makeBRProgressionTokenString", 
    "_BattleResultsFormatter__makeBattlePassProgressionString", 
    "_BattleResultsFormatter__makeCommendationsString", 
    "_BattleResultsFormatter__makeCreditsExString", 
    "_BattleResultsFormatter__makeCurrencyString", 
    "_BattleResultsFormatter__makeFLModifierString", 
    "_BattleResultsFormatter__makeGoldString", 
    "_BattleResultsFormatter__makeMapsTrainingMsgCtx", 
    "_BattleResultsFormatter__makeMapsTrainingRewardsMsg", 
    "_BattleResultsFormatter__makePiggyBankString", 
    "_BattleResultsFormatter__makeQuestsAchieve", 
    "_BattleResultsFormatter__makeRankedBonusString", 
    "_BattleResultsFormatter__makeRankedFlowStrings", 
    "_BattleResultsFormatter__makeSTPCoinString", 
    "_BattleResultsFormatter__makeVehicleLockString", 
    "_BattleResultsFormatter__makeXpExString", 
    "_BattleResultsFormatter__questsTemplateKey", 
    "_BattleResultsFormatter__rankedController", 
    "_BattleResultsFormatter__restBonusCtrl", 
    "_battleResultKeys", 
    "_formatMessages", 
    "_getAdditionalBonusValue", 
    "_getBattleResultsKey", 
    "_getBattleTypeDescr", 
    "_getFairplayData", 
    "_prepareFormatData", 
    "format", 
    "isNotify"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter"
  ]
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getBrProgressionTokenQuestBonus

- Kind: method
- Signature: (self, completedQuestIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getCoinsQuestBonus

- Kind: method
- Signature: (self, battleResults, currencyCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getRestBonusXPFactor

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeAchievementsAndBadgesStrings

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRCoinString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRProgressionTokenString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBattlePassProgressionString

- Kind: method
- Signature: (self, guiType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCommendationsString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCreditsExString

- Kind: method
- Signature: (self, accCredits, creditsPenalty, creditsContributionIn, creditsContributionOut)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCurrencyString

- Kind: method
- Signature: (self, currency, credit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeFLModifierString

- Kind: method
- Signature: (self, battleResults, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeGoldString

- Kind: method
- Signature: (self, gold)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingMsgCtx

- Kind: method
- Signature: (self, battleResults, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingRewardsMsg

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makePiggyBankString

- Kind: method
- Signature: (self, credits_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeQuestsAchieve

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedBonusString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedFlowStrings

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeSTPCoinString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeVehicleLockString

- Kind: method
- Signature: (self, vehicleNames, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeXpExString

- Kind: method
- Signature: (self, xp, battleResKey, xpPenalty, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._formatMessages

- Kind: method
- Signature: (self, message, arenaType, arenaCreateTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._getAdditionalBonusValue

- Kind: method
- Signature: (self, detailedRewards, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._getBattleResultsKey

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._getBattleTypeDescr

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._getFairplayData

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._prepareFormatData

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController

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

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattlePassController"
}

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

### story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IBattleResultsService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService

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

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ICustomizationService"
}

### story_mode.gui.messenger.formatters.service_channel.IItemsCache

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

### story_mode.gui.messenger.formatters.service_channel.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IItemsCache"
}

### story_mode.gui.messenger.formatters.service_channel.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IItemsCache"
}

### story_mode.gui.messenger.formatters.service_channel.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IItemsCache"
}

### story_mode.gui.messenger.formatters.service_channel.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IItemsCache"
}

### story_mode.gui.messenger.formatters.service_channel.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IItemsCache"
}

### story_mode.gui.messenger.formatters.service_channel.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IItemsCache"
}

### story_mode.gui.messenger.formatters.service_channel.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IItemsCache"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "awardShown", 
    "chooseSelectedMissionId", 
    "exitQueue", 
    "filterMissions", 
    "getFirstMission", 
    "getNextMission", 
    "goToBattle", 
    "goToHangar", 
    "goToQueue", 
    "isAnyTaskNotCompleted", 
    "isEnabled", 
    "isEventEntryPointVisible", 
    "isEventMissionSuitable", 
    "isFirstTaskNotCompleted", 
    "isInPrb", 
    "isMissionCompleted", 
    "isMissionLocked", 
    "isMissionTaskCompleted", 
    "isNewNeededForNewbies", 
    "isNewbieGuidanceNeeded", 
    "isOnboarding", 
    "isQuittingBattle", 
    "isSelectedMissionLocked", 
    "isSelectedMissionOnboarding", 
    "isShowActiveModeState", 
    "missions", 
    "needToShowAward", 
    "newMissionIdForNewbies", 
    "onMissionsConfigUpdated", 
    "onOutroVideoComplete", 
    "onSettingsUpdated", 
    "onSyncDataUpdated", 
    "popMissionProgressDiff", 
    "popWaitingToBeShownAwardData", 
    "quitBattle", 
    "selectedMissionId", 
    "setNewForNewbiesSeen", 
    "settings", 
    "startBattleMusic", 
    "startMusic", 
    "stopBattleMusic", 
    "stopMusic", 
    "storyModeInfoPageKey", 
    "switchPrb"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.awardShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.chooseSelectedMissionId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.exitQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.filterMissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.getFirstMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.getNextMission

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.goToBattle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.goToHangar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.goToQueue

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isAnyTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isEventEntryPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isEventMissionSuitable

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isFirstTaskNotCompleted

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isInPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isMissionCompleted

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isMissionLocked

- Kind: method
- Signature: (self, mission)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isMissionTaskCompleted

- Kind: method
- Signature: (self, missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isNewNeededForNewbies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isNewbieGuidanceNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isQuittingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isSelectedMissionLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isSelectedMissionOnboarding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isShowActiveModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.missions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.needToShowAward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.newMissionIdForNewbies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.onOutroVideoComplete

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.popMissionProgressDiff

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.popWaitingToBeShownAwardData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.quitBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.selectedMissionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.setNewForNewbiesSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.startBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.startMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.stopBattleMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.stopMusic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.storyModeInfoPageKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.IStoryModeController.switchPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.IStoryModeController"
}

### story_mode.gui.messenger.formatters.service_channel.MessageData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MessageData(data, settings)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### story_mode.gui.messenger.formatters.service_channel.MessageData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.MessageData"
}

### story_mode.gui.messenger.formatters.service_channel.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.MessageData"
}

### story_mode.gui.messenger.formatters.service_channel.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.MessageData"
}

### story_mode.gui.messenger.formatters.service_channel.MessageData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.MessageData"
}

### story_mode.gui.messenger.formatters.service_channel.MessageData.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.MessageData"
}

### story_mode.gui.messenger.formatters.service_channel.MissionId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "FIVE", 
    "FOUR", 
    "ONE", 
    "SEVEN", 
    "SIX", 
    "THREE", 
    "TWO", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### story_mode.gui.messenger.formatters.service_channel.SCENARIO_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LOSE", 
    "PARTIAL", 
    "WIN"
  ], 
  "bases": []
}

### story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getGuiSettings", 
    "canBeEmpty", 
    "format", 
    "isAsync", 
    "isNotify"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter.format

- Kind: method
- Signature: (self, data, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.StoryModeAwardFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_StoryModeAwardFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### story_mode.gui.messenger.formatters.service_channel.StoryModeAwardFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.StoryModeAwardFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.StoryModeResultsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_battlePass", 
    "_battleResultsService", 
    "_customizationService", 
    "_itemsCache", 
    "_prepareFormatData", 
    "_storyModeCtrl", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.BattleResultsFormatter"
  ]
}

### story_mode.gui.messenger.formatters.service_channel.StoryModeResultsFormatter._prepareFormatData

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.StoryModeResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.StoryModeResultsFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.StoryModeResultsFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.TimeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_messageDateTimeFormat", 
    "getActualMsgTimeStr", 
    "getLongDatetimeFormat", 
    "getLongTimeFormat", 
    "getMessageEmptyFormatU", 
    "getMessageLongDatetimeFormat", 
    "getMessageLongTimeFormat", 
    "getMessageShortDateFormat", 
    "getMessageTimeFormat", 
    "getShortDateFormat", 
    "getShortDatetimeFormat", 
    "getShortTimeDateFormat", 
    "getShortTimeFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getActualMsgTimeStr

- Kind: method
- Signature: (cls, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.TimeFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.TimeFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.TimeFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getMessageEmptyFormatU

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.TimeFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getMessageLongDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.TimeFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getMessageLongTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.TimeFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getMessageShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.TimeFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getMessageTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.TimeFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getShortDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.TimeFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getShortDatetimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.TimeFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getShortTimeDateFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.TimeFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getShortTimeFormat

- Kind: method
- Signature: (cls, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.messenger.formatters.service_channel.TimeFormatter"
}

### story_mode.gui.messenger.formatters.service_channel.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.messenger.formatters.service_channel.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.messenger.formatters.service_channel.getItemTypeID

- Kind: function
- Signature: (bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.messenger.formatters.service_channel.getRewardList

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.messenger.formatters.service_channel.getTasksCount

- Kind: function
- Signature: (progressInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.messenger.formatters.service_channel.getUserName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.messenger.formatters.service_channel.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.messenger.formatters.service_channel.viewvalues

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

- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getBrProgressionTokenQuestBonus (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getCoinsQuestBonus (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getRestBonusXPFactor (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeAchievementsAndBadgesStrings (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRCoinString (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRProgressionTokenString (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBattlePassProgressionString (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCommendationsString (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCreditsExString (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCurrencyString (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeFLModifierString (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeGoldString (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingMsgCtx (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingRewardsMsg (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makePiggyBankString (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeQuestsAchieve (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedBonusString (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedFlowStrings (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeSTPCoinString (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeVehicleLockString (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeXpExString (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._formatMessages (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._getAdditionalBonusValue (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._getBattleResultsKey (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._getBattleTypeDescr (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._getFairplayData (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter._prepareFormatData (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter.format (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter.isNotify (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.BattleResultsFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.activateChapter (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterConfig (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterIDs (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterIndex (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterState (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getFreePoints (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getLevelPoints (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getLevelProgression (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getRewardLogic (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getRewardTypes (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSeasonID (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSeasonNum (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSingleAward (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getState (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getStylesConfig (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.hasExtra (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isActive (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isBought (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isChapterActive (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isChapterExists (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isCompleted (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isDisabled (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isEnabled (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isExtraChapter (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isFinalLevel (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isHoliday (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isPaused (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isRareLevel (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isValidBattleType (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isVisible (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.takeAllRewards (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.clear (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.fini (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.getResultsVO (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.init (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.postResult (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.requestEmblem (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.requestResults (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.buyItems (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.closeCustomization (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.createCtx (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.destroyCtx (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.fini (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getAnchorParams (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getCamouflages (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getCtx (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getHightlighter (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getItemByCD (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getItemByID (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getItems (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getPaints (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getSelectionMode (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getStyles (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.highlightRegions (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.init (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.isRegionSelected (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.resetHighlighting (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.selectRegions (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.sellItem (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.setDOFenabled (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.setDOFparams (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.showCustomization (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.startHighlighter (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.stopHighlighter (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_PROPERTY → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.isOver3dScene (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — DECLARES_PROPERTY → story_mode.gui.messenger.formatters.service_channel.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.messenger.formatters.service_channel.IItemsCache — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IItemsCache.fini (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IItemsCache — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IItemsCache.init (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IItemsCache — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IItemsCache.onDisconnected (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IItemsCache — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IItemsCache.update (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IItemsCache — DECLARES_PROPERTY → story_mode.gui.messenger.formatters.service_channel.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.IItemsCache — DECLARES_PROPERTY → story_mode.gui.messenger.formatters.service_channel.IItemsCache.items (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.IItemsCache — DECLARES_PROPERTY → story_mode.gui.messenger.formatters.service_channel.IItemsCache.waitForSync (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — DECLARES_PROPERTY → story_mode.gui.messenger.formatters.service_channel.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.IStoryModeController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.MessageData._asdict (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.MessageData._make (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.MessageData._replace (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.MessageData — DECLARES_PROPERTY → story_mode.gui.messenger.formatters.service_channel.MessageData.data (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.MessageData — DECLARES_PROPERTY → story_mode.gui.messenger.formatters.service_channel.MessageData.settings (Runtime property descriptor)
- story_mode.gui.messenger.formatters.service_channel.MessageData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- story_mode.gui.messenger.formatters.service_channel.MissionId — INHERITS → enum.IntEnum (Runtime class __bases__)
- story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter.format (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.ServiceChannelFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.messenger.formatters.service_channel.StoryModeAwardFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.StoryModeAwardFormatter.format (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.StoryModeAwardFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- story_mode.gui.messenger.formatters.service_channel.StoryModeResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.StoryModeResultsFormatter._prepareFormatData (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.StoryModeResultsFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.StoryModeResultsFormatter.format (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.StoryModeResultsFormatter — INHERITS → messenger.formatters.service_channel.BattleResultsFormatter (Runtime class __bases__)
- story_mode.gui.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.TimeFormatter — DECLARES_METHOD → story_mode.gui.messenger.formatters.service_channel.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- story_mode.gui.messenger.formatters.service_channel.TimeFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.messenger.formatters.service_channel — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- story_mode.gui.messenger.formatters.service_channel — IMPORTS → helpers.dependency (Runtime module namespace reference)
- story_mode.gui.messenger.formatters.service_channel — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- story_mode.gui.messenger.formatters.service_channel — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:37Z | runtime_introspection | Read-only REPL inventory: 292 symbols and 286 relationships.
