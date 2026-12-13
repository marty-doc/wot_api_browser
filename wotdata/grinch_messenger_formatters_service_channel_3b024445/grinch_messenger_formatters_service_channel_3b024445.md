# grinch.messenger.formatters.service_channel runtime API

- Module: grinch.messenger.formatters.service_channel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:46Z
- Symbols: 79
- Resources: 0

## Runtime symbols

### grinch.messenger.formatters.service_channel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BattleResultsFormatter", 
    "EventStates", 
    "GrinchBattleResultsFormatter", 
    "GrinchCongratulationsMessageFormatter", 
    "GrinchEventStateMessageFormatter", 
    "IGrinchProgressionController", 
    "MessageData", 
    "R", 
    "ServiceChannelFormatter", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_settings", 
    "logging"
  ]
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter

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

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getBrProgressionTokenQuestBonus

- Kind: method
- Signature: (self, completedQuestIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getCoinsQuestBonus

- Kind: method
- Signature: (self, battleResults, currencyCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getRestBonusXPFactor

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeAchievementsAndBadgesStrings

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRCoinString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRProgressionTokenString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBattlePassProgressionString

- Kind: method
- Signature: (self, guiType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCommendationsString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCreditsExString

- Kind: method
- Signature: (self, accCredits, creditsPenalty, creditsContributionIn, creditsContributionOut)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCurrencyString

- Kind: method
- Signature: (self, currency, credit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeFLModifierString

- Kind: method
- Signature: (self, battleResults, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeGoldString

- Kind: method
- Signature: (self, gold)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingMsgCtx

- Kind: method
- Signature: (self, battleResults, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingRewardsMsg

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makePiggyBankString

- Kind: method
- Signature: (self, credits_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeQuestsAchieve

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedBonusString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedFlowStrings

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeSTPCoinString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeVehicleLockString

- Kind: method
- Signature: (self, vehicleNames, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeXpExString

- Kind: method
- Signature: (self, xp, battleResKey, xpPenalty, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._formatMessages

- Kind: method
- Signature: (self, message, arenaType, arenaCreateTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._getAdditionalBonusValue

- Kind: method
- Signature: (self, detailedRewards, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._getBattleResultsKey

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._getBattleTypeDescr

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._getFairplayData

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter._prepareFormatData

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.BattleResultsFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.BattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.EventStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BATTLES_FINISH", 
    "ENDED", 
    "RESUME", 
    "START", 
    "SUSPEND", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.messenger.formatters.service_channel.GrinchBattleResultsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_GrinchBattleResultsFormatter__makeTotalPointsString", 
    "_prepareFormatData"
  ], 
  "bases": [
    "messenger.formatters.service_channel.BattleResultsFormatter"
  ]
}

### grinch.messenger.formatters.service_channel.GrinchBattleResultsFormatter._GrinchBattleResultsFormatter__makeTotalPointsString

- Kind: method
- Signature: (message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.GrinchBattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.GrinchBattleResultsFormatter._prepareFormatData

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.GrinchBattleResultsFormatter"
}

### grinch.messenger.formatters.service_channel.GrinchCongratulationsMessageFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_GrinchCongratulationsMessageFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### grinch.messenger.formatters.service_channel.GrinchCongratulationsMessageFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.GrinchCongratulationsMessageFormatter"
}

### grinch.messenger.formatters.service_channel.GrinchEventStateMessageFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_GrinchEventStateMessageFormatter__TEMPLATES", 
    "_grinchProgressionCtrl", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### grinch.messenger.formatters.service_channel.GrinchEventStateMessageFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.GrinchEventStateMessageFormatter"
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "enoughForClaimReward", 
    "getChapterDates", 
    "getClaimableRewardsSeenCount", 
    "getConfig", 
    "getCurrentChapter", 
    "getCurrentSeasonChapters", 
    "getEndEventDate", 
    "getFinalStepPrice", 
    "getGrinchVehicles", 
    "getIsFirstEntry", 
    "getMaxChapterStep", 
    "getNextChapter", 
    "getPoints", 
    "getPointsSeenCount", 
    "getPreviousPointsCount", 
    "getProgressionState", 
    "getStartEventDate", 
    "getTimeTillSeasonStart", 
    "getUserProgression", 
    "isEnabled", 
    "isStepClaimed", 
    "onDataUpdated", 
    "setClaimableRewardsSeenCount", 
    "setIsFirstEntry", 
    "setPointsSeenCount", 
    "setPreviousPointsCount", 
    "token"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.enoughForClaimReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getChapterDates

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getClaimableRewardsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getCurrentChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getCurrentSeasonChapters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getEndEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getFinalStepPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getGrinchVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getIsFirstEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getMaxChapterStep

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getNextChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getPointsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getPreviousPointsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getProgressionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getStartEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getTimeTillSeasonStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.getUserProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.isStepClaimed

- Kind: method
- Signature: (self, chapterId, stepId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.setClaimableRewardsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.setIsFirstEntry

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.setPointsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.setPreviousPointsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

### grinch.messenger.formatters.service_channel.IGrinchProgressionController.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.messenger.formatters.service_channel.IGrinchProgressionController"
}

### grinch.messenger.formatters.service_channel.MessageData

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

### grinch.messenger.formatters.service_channel.MessageData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.MessageData"
}

### grinch.messenger.formatters.service_channel.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.MessageData"
}

### grinch.messenger.formatters.service_channel.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.MessageData"
}

### grinch.messenger.formatters.service_channel.MessageData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.messenger.formatters.service_channel.MessageData"
}

### grinch.messenger.formatters.service_channel.MessageData.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.messenger.formatters.service_channel.MessageData"
}

### grinch.messenger.formatters.service_channel.ServiceChannelFormatter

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

### grinch.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### grinch.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### grinch.messenger.formatters.service_channel.ServiceChannelFormatter.format

- Kind: method
- Signature: (self, data, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### grinch.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### grinch.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### grinch.messenger.formatters.service_channel._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getBrProgressionTokenQuestBonus (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getCoinsQuestBonus (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getRestBonusXPFactor (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeAchievementsAndBadgesStrings (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRCoinString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRProgressionTokenString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBattlePassProgressionString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCommendationsString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCreditsExString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCurrencyString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeFLModifierString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeGoldString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingMsgCtx (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingRewardsMsg (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makePiggyBankString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeQuestsAchieve (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedBonusString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedFlowStrings (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeSTPCoinString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeVehicleLockString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeXpExString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._formatMessages (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._getAdditionalBonusValue (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._getBattleResultsKey (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._getBattleTypeDescr (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._getFairplayData (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter._prepareFormatData (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter.format (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.BattleResultsFormatter.isNotify (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.BattleResultsFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- grinch.messenger.formatters.service_channel.EventStates — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.messenger.formatters.service_channel.GrinchBattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.GrinchBattleResultsFormatter._GrinchBattleResultsFormatter__makeTotalPointsString (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.GrinchBattleResultsFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.GrinchBattleResultsFormatter._prepareFormatData (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.GrinchBattleResultsFormatter — INHERITS → messenger.formatters.service_channel.BattleResultsFormatter (Runtime class __bases__)
- grinch.messenger.formatters.service_channel.GrinchCongratulationsMessageFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.GrinchCongratulationsMessageFormatter.format (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.GrinchCongratulationsMessageFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- grinch.messenger.formatters.service_channel.GrinchEventStateMessageFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.GrinchEventStateMessageFormatter.format (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.GrinchEventStateMessageFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.service_channel.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.service_channel.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.service_channel.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.service_channel.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.service_channel.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.service_channel.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.service_channel.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.service_channel.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.service_channel.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.service_channel.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.service_channel.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.service_channel.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.service_channel.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.service_channel.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.service_channel.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.service_channel.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.service_channel.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.service_channel.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.service_channel.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.service_channel.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.service_channel.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.service_channel.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.service_channel.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — DECLARES_PROPERTY → grinch.messenger.formatters.service_channel.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — DECLARES_PROPERTY → grinch.messenger.formatters.service_channel.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — DECLARES_PROPERTY → grinch.messenger.formatters.service_channel.IGrinchProgressionController.token (Runtime property descriptor)
- grinch.messenger.formatters.service_channel.IGrinchProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → grinch.messenger.formatters.service_channel.MessageData._asdict (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → grinch.messenger.formatters.service_channel.MessageData._make (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → grinch.messenger.formatters.service_channel.MessageData._replace (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.MessageData — DECLARES_PROPERTY → grinch.messenger.formatters.service_channel.MessageData.data (Runtime property descriptor)
- grinch.messenger.formatters.service_channel.MessageData — DECLARES_PROPERTY → grinch.messenger.formatters.service_channel.MessageData.settings (Runtime property descriptor)
- grinch.messenger.formatters.service_channel.MessageData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- grinch.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.ServiceChannelFormatter.format (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → grinch.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- grinch.messenger.formatters.service_channel.ServiceChannelFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.messenger.formatters.service_channel — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch.messenger.formatters.service_channel — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- grinch.messenger.formatters.service_channel — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch.messenger.formatters.service_channel — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:14Z | runtime_introspection | Read-only REPL inventory: 79 symbols and 81 relationships.
