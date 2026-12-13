# last_stand.messenger.formatters.service_channel runtime API

- Module: last_stand.messenger.formatters.service_channel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:43Z
- Symbols: 74
- Resources: 0

## Runtime symbols

### last_stand.messenger.formatters.service_channel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "ACHIEVEMENT_BLOCK", 
    "AUTO_MAINTENANCE_RESULT", 
    "AUTO_MAINTENANCE_TYPE", 
    "ArtefactsSettings", 
    "AutoMaintenanceFormatter", 
    "BADGES_BLOCK", 
    "BattleResultsFormatter", 
    "Currency", 
    "DB_ID_TO_RECORD", 
    "IGNORED_BY_BATTLE_RESULTS", 
    "LSAutoMaintenanceFormatter", 
    "LSBattleResultsFormatter", 
    "LSProgressPointsFormatter", 
    "MessageData", 
    "ProgressPointsSettings", 
    "R", 
    "ServiceChannelFormatter", 
    "_getRaresAchievementsStrings", 
    "absolute_import", 
    "backport", 
    "g_settings", 
    "getAchievementFactory", 
    "getBWFormatter", 
    "text_styles", 
    "viewitems", 
    "viewvalues"
  ]
}

### last_stand.messenger.formatters.service_channel.ACHIEVEMENT_BLOCK

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CLAN", 
    "CLIENT", 
    "EPIC_BATTLE", 
    "FALLOUT", 
    "FORT", 
    "HISTORICAL", 
    "RARE", 
    "RATED_7X7", 
    "SINGLE", 
    "SINGLE_7X7", 
    "STEAM", 
    "TEAM_7X7", 
    "TOTAL", 
    "UNIQUE"
  ], 
  "bases": []
}

### last_stand.messenger.formatters.service_channel.AUTO_MAINTENANCE_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BUY_NOT_AUTO_EQUIP", 
    "DISABLED_OPTION", 
    "NOT_ENOUGH_ASSETS", 
    "NOT_PERFORMED", 
    "OK", 
    "RENT_IS_ALMOST_OVER", 
    "RENT_IS_OVER"
  ], 
  "bases": []
}

### last_stand.messenger.formatters.service_channel.AUTO_MAINTENANCE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CUSTOMIZATION", 
    "EQUIP", 
    "EQUIP_BOOSTER", 
    "LOAD_AMMO", 
    "REPAIR"
  ], 
  "bases": []
}

### last_stand.messenger.formatters.service_channel.ArtefactsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ARTEFACT", 
    "QUEST_PREFIX", 
    "TOKEN_PREFIX", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_AutoMaintenanceFormatter__currencyTemplates", 
    "_AutoMaintenanceFormatter__messages", 
    "_AutoMaintenanceFormatter__serviceChannelMessages", 
    "_getTemplateByCurrency", 
    "_overriddenMessages", 
    "format", 
    "isNotify", 
    "itemsCache"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter"
  ]
}

### last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter._getTemplateByCurrency

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter"
}

### last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter"
}

### last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter"
}

### last_stand.messenger.formatters.service_channel.BADGES_BLOCK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter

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

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getBrProgressionTokenQuestBonus

- Kind: method
- Signature: (self, completedQuestIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getCoinsQuestBonus

- Kind: method
- Signature: (self, battleResults, currencyCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getRestBonusXPFactor

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeAchievementsAndBadgesStrings

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRCoinString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRProgressionTokenString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBattlePassProgressionString

- Kind: method
- Signature: (self, guiType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCommendationsString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCreditsExString

- Kind: method
- Signature: (self, accCredits, creditsPenalty, creditsContributionIn, creditsContributionOut)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCurrencyString

- Kind: method
- Signature: (self, currency, credit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeFLModifierString

- Kind: method
- Signature: (self, battleResults, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeGoldString

- Kind: method
- Signature: (self, gold)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingMsgCtx

- Kind: method
- Signature: (self, battleResults, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingRewardsMsg

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makePiggyBankString

- Kind: method
- Signature: (self, credits_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeQuestsAchieve

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedBonusString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedFlowStrings

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeSTPCoinString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeVehicleLockString

- Kind: method
- Signature: (self, vehicleNames, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeXpExString

- Kind: method
- Signature: (self, xp, battleResKey, xpPenalty, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._formatMessages

- Kind: method
- Signature: (self, message, arenaType, arenaCreateTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._getAdditionalBonusValue

- Kind: method
- Signature: (self, detailedRewards, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._getBattleResultsKey

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._getBattleTypeDescr

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._getFairplayData

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter._prepareFormatData

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.BattleResultsFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.BattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.Currency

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

### last_stand.messenger.formatters.service_channel.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.Currency"
}

### last_stand.messenger.formatters.service_channel.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.Currency"
}

### last_stand.messenger.formatters.service_channel.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.Currency"
}

### last_stand.messenger.formatters.service_channel.LSAutoMaintenanceFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_overriddenMessages"
  ], 
  "bases": [
    "messenger.formatters.service_channel.AutoMaintenanceFormatter"
  ]
}

### last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "R_SERVICE_CHANNEL_MESSAGES", 
    "_LSBattleResultsFormatter__makeAchievementsAndBadgesStrings", 
    "_LSBattleResultsFormatter__makeArtefactString", 
    "_LSBattleResultsFormatter__makeBattleResultString", 
    "_battleResultKeys", 
    "_getBattleTypeDescr", 
    "_getDifficultyLevel", 
    "_getTemplateName", 
    "_prepareFormatData"
  ], 
  "bases": [
    "messenger.formatters.service_channel.BattleResultsFormatter"
  ]
}

### last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._LSBattleResultsFormatter__makeAchievementsAndBadgesStrings

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._LSBattleResultsFormatter__makeArtefactString

- Kind: method
- Signature: (self, artefacts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._LSBattleResultsFormatter__makeBattleResultString

- Kind: method
- Signature: (self, lsPhase, lsPhasesCount, isWinner, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._getBattleTypeDescr

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._getDifficultyLevel

- Kind: method
- Signature: (bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._getTemplateName

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._prepareFormatData

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter"
}

### last_stand.messenger.formatters.service_channel.LSProgressPointsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_MSG_KEY", 
    "_getMessage", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### last_stand.messenger.formatters.service_channel.LSProgressPointsFormatter._getMessage

- Kind: method
- Signature: (self, isAdded, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.LSProgressPointsFormatter"
}

### last_stand.messenger.formatters.service_channel.LSProgressPointsFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.LSProgressPointsFormatter"
}

### last_stand.messenger.formatters.service_channel.MessageData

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

### last_stand.messenger.formatters.service_channel.MessageData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.MessageData"
}

### last_stand.messenger.formatters.service_channel.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.MessageData"
}

### last_stand.messenger.formatters.service_channel.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.MessageData"
}

### last_stand.messenger.formatters.service_channel.MessageData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.messenger.formatters.service_channel.MessageData"
}

### last_stand.messenger.formatters.service_channel.MessageData.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.messenger.formatters.service_channel.MessageData"
}

### last_stand.messenger.formatters.service_channel.ProgressPointsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BONUS_NAME", 
    "NOTIFY_TOKEN", 
    "TOKEN", 
    "TOKEN_LIMIT", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.messenger.formatters.service_channel.ServiceChannelFormatter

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

### last_stand.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### last_stand.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### last_stand.messenger.formatters.service_channel.ServiceChannelFormatter.format

- Kind: method
- Signature: (self, data, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### last_stand.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### last_stand.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### last_stand.messenger.formatters.service_channel._getRaresAchievementsStrings

- Kind: function
- Signature: (battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.messenger.formatters.service_channel.getAchievementFactory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.messenger.formatters.service_channel.getBWFormatter

- Kind: function
- Signature: (currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.messenger.formatters.service_channel.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.messenger.formatters.service_channel.viewvalues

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

- last_stand.messenger.formatters.service_channel.ArtefactsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter._getTemplateByCurrency (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter.format (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter.isNotify (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.AutoMaintenanceFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getBrProgressionTokenQuestBonus (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getCoinsQuestBonus (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getRestBonusXPFactor (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeAchievementsAndBadgesStrings (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRCoinString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRProgressionTokenString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBattlePassProgressionString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCommendationsString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCreditsExString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCurrencyString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeFLModifierString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeGoldString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingMsgCtx (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingRewardsMsg (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makePiggyBankString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeQuestsAchieve (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedBonusString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedFlowStrings (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeSTPCoinString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeVehicleLockString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeXpExString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._formatMessages (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._getAdditionalBonusValue (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._getBattleResultsKey (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._getBattleTypeDescr (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._getFairplayData (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter._prepareFormatData (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter.format (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.BattleResultsFormatter.isNotify (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.BattleResultsFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- last_stand.messenger.formatters.service_channel.Currency — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.Currency.convertExternal (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.Currency — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.Currency.currencyExternalName (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.Currency — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.Currency.currencyInternalName (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.messenger.formatters.service_channel.LSAutoMaintenanceFormatter — INHERITS → messenger.formatters.service_channel.AutoMaintenanceFormatter (Runtime class __bases__)
- last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._LSBattleResultsFormatter__makeAchievementsAndBadgesStrings (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._LSBattleResultsFormatter__makeArtefactString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._LSBattleResultsFormatter__makeBattleResultString (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._getBattleTypeDescr (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._getDifficultyLevel (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._getTemplateName (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter._prepareFormatData (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.LSBattleResultsFormatter — INHERITS → messenger.formatters.service_channel.BattleResultsFormatter (Runtime class __bases__)
- last_stand.messenger.formatters.service_channel.LSProgressPointsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.LSProgressPointsFormatter._getMessage (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.LSProgressPointsFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.LSProgressPointsFormatter.format (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.LSProgressPointsFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- last_stand.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.MessageData._asdict (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.MessageData._make (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.MessageData._replace (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.MessageData — DECLARES_PROPERTY → last_stand.messenger.formatters.service_channel.MessageData.data (Runtime property descriptor)
- last_stand.messenger.formatters.service_channel.MessageData — DECLARES_PROPERTY → last_stand.messenger.formatters.service_channel.MessageData.settings (Runtime property descriptor)
- last_stand.messenger.formatters.service_channel.MessageData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- last_stand.messenger.formatters.service_channel.ProgressPointsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.ServiceChannelFormatter.format (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → last_stand.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- last_stand.messenger.formatters.service_channel.ServiceChannelFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.messenger.formatters.service_channel — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- last_stand.messenger.formatters.service_channel — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:43Z | runtime_introspection | Read-only REPL inventory: 74 symbols and 66 relationships.
