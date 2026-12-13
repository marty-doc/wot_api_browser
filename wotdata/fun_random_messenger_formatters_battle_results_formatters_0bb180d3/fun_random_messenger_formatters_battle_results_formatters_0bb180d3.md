# fun_random.messenger.formatters.battle_results_formatters runtime API

- Module: fun_random.messenger.formatters.battle_results_formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:16Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### fun_random.messenger.formatters.battle_results_formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BattleResultsFormatter", 
    "FunBattleResultsFormatter", 
    "FunRandomBattleResultsSubFormatter", 
    "MessageData", 
    "WaitItemsSyncFormatter", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "collectBattleResultsMessageSubFormatter"
  ]
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter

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

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__getBrProgressionTokenQuestBonus

- Kind: method
- Signature: (self, completedQuestIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__getCoinsQuestBonus

- Kind: method
- Signature: (self, battleResults, currencyCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__getRestBonusXPFactor

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeAchievementsAndBadgesStrings

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeBRCoinString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeBRProgressionTokenString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeBattlePassProgressionString

- Kind: method
- Signature: (self, guiType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeCommendationsString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeCreditsExString

- Kind: method
- Signature: (self, accCredits, creditsPenalty, creditsContributionIn, creditsContributionOut)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeCurrencyString

- Kind: method
- Signature: (self, currency, credit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeFLModifierString

- Kind: method
- Signature: (self, battleResults, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeGoldString

- Kind: method
- Signature: (self, gold)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingMsgCtx

- Kind: method
- Signature: (self, battleResults, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingRewardsMsg

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makePiggyBankString

- Kind: method
- Signature: (self, credits_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeQuestsAchieve

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeRankedBonusString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeRankedFlowStrings

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeSTPCoinString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeVehicleLockString

- Kind: method
- Signature: (self, vehicleNames, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeXpExString

- Kind: method
- Signature: (self, xp, battleResKey, xpPenalty, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._formatMessages

- Kind: method
- Signature: (self, message, arenaType, arenaCreateTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._getAdditionalBonusValue

- Kind: method
- Signature: (self, detailedRewards, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._getBattleResultsKey

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._getBattleTypeDescr

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._getFairplayData

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._prepareFormatData

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.FunBattleResultsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter"
  ]
}

### fun_random.messenger.formatters.battle_results_formatters.FunBattleResultsFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.FunBattleResultsFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.FunRandomBattleResultsSubFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.BattleResultsFormatter"
  ]
}

### fun_random.messenger.formatters.battle_results_formatters.MessageData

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

### fun_random.messenger.formatters.battle_results_formatters.MessageData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.MessageData"
}

### fun_random.messenger.formatters.battle_results_formatters.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.MessageData"
}

### fun_random.messenger.formatters.battle_results_formatters.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.MessageData"
}

### fun_random.messenger.formatters.battle_results_formatters.MessageData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.MessageData"
}

### fun_random.messenger.formatters.battle_results_formatters.MessageData.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.MessageData"
}

### fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_WaitItemsSyncFormatter__onSyncCompleted", 
    "_WaitItemsSyncFormatter__registerHandler", 
    "_WaitItemsSyncFormatter__unregisterHandler", 
    "_itemsCache", 
    "_waitForSyncItems", 
    "isAsync"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__onSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__registerHandler

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__unregisterHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter._waitForSyncItems

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter"
}

### fun_random.messenger.formatters.battle_results_formatters.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.messenger.formatters.battle_results_formatters.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.messenger.formatters.battle_results_formatters.collectBattleResultsMessageSubFormatter

- Kind: function
- Signature: (arenaGuiType)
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

- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__getBrProgressionTokenQuestBonus (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__getCoinsQuestBonus (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__getRestBonusXPFactor (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeAchievementsAndBadgesStrings (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeBRCoinString (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeBRProgressionTokenString (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeBattlePassProgressionString (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeCommendationsString (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeCreditsExString (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeCurrencyString (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeFLModifierString (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeGoldString (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingMsgCtx (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingRewardsMsg (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makePiggyBankString (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeQuestsAchieve (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeRankedBonusString (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeRankedFlowStrings (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeSTPCoinString (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeVehicleLockString (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._BattleResultsFormatter__makeXpExString (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._formatMessages (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._getAdditionalBonusValue (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._getBattleResultsKey (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._getBattleTypeDescr (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._getFairplayData (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter._prepareFormatData (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter.format (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter.isNotify (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.BattleResultsFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.battle_results_formatters.FunBattleResultsFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.FunBattleResultsFormatter.format (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.FunBattleResultsFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.battle_results_formatters.FunRandomBattleResultsSubFormatter — INHERITS → messenger.formatters.service_channel.BattleResultsFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.battle_results_formatters.MessageData — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.MessageData._asdict (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.MessageData — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.MessageData._make (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.MessageData — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.MessageData._replace (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.MessageData — DECLARES_PROPERTY → fun_random.messenger.formatters.battle_results_formatters.MessageData.data (Runtime property descriptor)
- fun_random.messenger.formatters.battle_results_formatters.MessageData — DECLARES_PROPERTY → fun_random.messenger.formatters.battle_results_formatters.MessageData.settings (Runtime property descriptor)
- fun_random.messenger.formatters.battle_results_formatters.MessageData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__onSyncCompleted (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__registerHandler (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__unregisterHandler (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter._waitForSyncItems (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter — DECLARES_METHOD → fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter.isAsync (Runtime class dictionary)
- fun_random.messenger.formatters.battle_results_formatters.WaitItemsSyncFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:33Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 45 relationships.
