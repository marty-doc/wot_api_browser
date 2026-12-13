# holiday_ops.messenger.formatters.service_channel runtime API

- Module: holiday_ops.messenger.formatters.service_channel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:22Z
- Symbols: 313
- Resources: 0

## Runtime symbols

### holiday_ops.messenger.formatters.service_channel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    "BattleResultsFormatter", 
    "CELEBRITY_MARATHON_PREFIX", 
    "CELEBRITY_QUESTS_PREFIX", 
    "CelebrityQuestTokenParts", 
    "ClientSysMessageFormatter", 
    "Currency", 
    "CustomizationsBonus", 
    "EOL", 
    "EconomicBonusHelper", 
    "GuestQuestTokenActionType", 
    "GuestsQuestsConfigHelper", 
    "GuestsQuestsTokens", 
    "HOBattleResultsFormatter", 
    "HOCelebrityGuestQuestRewardFormatter", 
    "HOChallengeAchievesFormatter", 
    "HOCollectingFormatter", 
    "HOCollectionRewardFormatter", 
    "HOCurrency", 
    "HOCurrencyFinancialOperationFormatter", 
    "HOErrorNotificationFormatter", 
    "HOEventFormatter", 
    "HOGFSMFormatter", 
    "HOGuestQuestCompletedFormatter", 
    "HOInvoiceReceivedFormatter", 
    "HOLootBoxSystemAchievesFormatter", 
    "HOQuestAchievesFormatter", 
    "HOResourcesConvertedFormatter", 
    "HOSackBoughtFormatter", 
    "HOTokenQuestsFormatter", 
    "HO_ERROR_TYPE", 
    "ICelebritySceneController", 
    "I_T", 
    "InvoiceReceivedFormatter", 
    "LootBoxSystemAchievesFormatter", 
    "MASTERY_CHALLENGE_DISCOUNT_TOKEN", 
    "MasteryPurchasedFormatter", 
    "MessageData", 
    "NotificationGuiSettings", 
    "NotificationPriorityLevel", 
    "PetItem", 
    "PetsBonus", 
    "QuestAchievesFormatter", 
    "R", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "SCH_CLIENT_MSG_TYPE", 
    "SackBundleRewardsFormatter", 
    "ServiceChannelFormatter", 
    "TOKEN_VARIADIC_DISCOUNT_PREFIX", 
    "TOY_COLLECTIONS", 
    "TOY_PREFIX", 
    "TokenQuestsFormatter", 
    "VariadicDiscount", 
    "VehiclesBonus", 
    "_ECONOMIC_BONUS_ORDER", 
    "_RESOURCES_ORDER", 
    "_extendCustomizationData", 
    "_getAchievementsFromQuestData", 
    "_getEconomicBonusSortOrder", 
    "_getToys", 
    "absolute_import", 
    "backport", 
    "collectibles", 
    "dependency", 
    "first", 
    "g_settings", 
    "getBWFormatter", 
    "getCoinToken", 
    "getHORecruitInfo", 
    "getMasteryBonus", 
    "getMergedBonusesFromDicts", 
    "getRewardCelebrityQuests", 
    "getSackOwnerLevel", 
    "makeHtmlString", 
    "text_styles", 
    "toPrettySingleBonusValue", 
    "typing", 
    "vehicles_core"
  ]
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter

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

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getBrProgressionTokenQuestBonus

- Kind: method
- Signature: (self, completedQuestIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getCoinsQuestBonus

- Kind: method
- Signature: (self, battleResults, currencyCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getRestBonusXPFactor

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeAchievementsAndBadgesStrings

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRCoinString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRProgressionTokenString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBattlePassProgressionString

- Kind: method
- Signature: (self, guiType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCommendationsString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCreditsExString

- Kind: method
- Signature: (self, accCredits, creditsPenalty, creditsContributionIn, creditsContributionOut)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCurrencyString

- Kind: method
- Signature: (self, currency, credit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeFLModifierString

- Kind: method
- Signature: (self, battleResults, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeGoldString

- Kind: method
- Signature: (self, gold)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingMsgCtx

- Kind: method
- Signature: (self, battleResults, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingRewardsMsg

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makePiggyBankString

- Kind: method
- Signature: (self, credits_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeQuestsAchieve

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedBonusString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedFlowStrings

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeSTPCoinString

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeVehicleLockString

- Kind: method
- Signature: (self, vehicleNames, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeXpExString

- Kind: method
- Signature: (self, xp, battleResKey, xpPenalty, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._formatMessages

- Kind: method
- Signature: (self, message, arenaType, arenaCreateTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._getAdditionalBonusValue

- Kind: method
- Signature: (self, detailedRewards, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._getBattleResultsKey

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._getBattleTypeDescr

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._getFairplayData

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._prepareFormatData

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.CELEBRITY_MARATHON_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.messenger.formatters.service_channel.CELEBRITY_QUESTS_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "COMMANDER", 
    "DAY", 
    "DECAL", 
    "DIGIT_SEPARATOR", 
    "FULL_REWARD", 
    "FULL_SEAL", 
    "FULL_SEAL_TOKEN", 
    "INSCRIPTION", 
    "MARATHON_MASTERY_PREFIX", 
    "MARATHON_PREFIX", 
    "PREFIX", 
    "QUEST", 
    "QUEST_IDS", 
    "QUEST_TYPES", 
    "REROLL", 
    "REROLL_TOKEN", 
    "REWARD", 
    "REWARDS", 
    "SEAL", 
    "SEAL_TOKEN", 
    "SEPARATOR", 
    "STYLE", 
    "TYPE", 
    "_CelebrityQuestTokenParts__splitQuestID", 
    "getFullQuestIDSortKey", 
    "getFullQuestInfo", 
    "getFullQuestOrderInfo", 
    "getTypeFromFullQuestID", 
    "isBattleQuestID", 
    "isCelebrityFullQuestID", 
    "isDayQuestID", 
    "isRerollQuestsID", 
    "isRewardQuestID", 
    "makeQuestID", 
    "makeQuestIDFromDigits", 
    "makeQuestIDFromFullQuestID", 
    "makeQuestRerollToken", 
    "makeQuestRerollTokenByFullQuestID", 
    "makeRewardsQuestIDFromFullQuestID", 
    "makeRewardsQuestIDFromQuestID", 
    "makeUpcomingRewardsQuestID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.getFullQuestIDSortKey

- Kind: method
- Signature: (cls, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.getFullQuestInfo

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.getFullQuestOrderInfo

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.getTypeFromFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.isBattleQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.isCelebrityFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.isDayQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.isRerollQuestsID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.isRewardQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.makeQuestID

- Kind: method
- Signature: (cls, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.makeQuestIDFromDigits

- Kind: method
- Signature: (cls, typeNum, questNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.makeQuestRerollToken

- Kind: method
- Signature: (cls, questInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID

- Kind: method
- Signature: (cls, questID, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.service_channel.ClientSysMessageFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ClientSysMessageFormatter__templateKey", 
    "_getGuiSettings", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### holiday_ops.messenger.formatters.service_channel.ClientSysMessageFormatter._getGuiSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.ClientSysMessageFormatter"
}

### holiday_ops.messenger.formatters.service_channel.ClientSysMessageFormatter.format

- Kind: method
- Signature: (self, data, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.ClientSysMessageFormatter"
}

### holiday_ops.messenger.formatters.service_channel.Currency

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

### holiday_ops.messenger.formatters.service_channel.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.Currency"
}

### holiday_ops.messenger.formatters.service_channel.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.Currency"
}

### holiday_ops.messenger.formatters.service_channel.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.Currency"
}

### holiday_ops.messenger.formatters.service_channel.CustomizationsBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_CustomizationsBonus__getCommonAwardsVOs", 
    "_CustomizationsBonus__getItemTypeStr", 
    "_CustomizationsBonus__itemTooltip", 
    "_getWrappedBonusList", 
    "c11n", 
    "compensation", 
    "getC11nItem", 
    "getCustomizations", 
    "getList", 
    "getWrappedBonus", 
    "hasAnyCustomCompensations", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### holiday_ops.messenger.formatters.service_channel.CustomizationsBonus._CustomizationsBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CustomizationsBonus"
}

### holiday_ops.messenger.formatters.service_channel.CustomizationsBonus._CustomizationsBonus__getItemTypeStr

- Kind: method
- Signature: (self, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CustomizationsBonus"
}

### holiday_ops.messenger.formatters.service_channel.CustomizationsBonus._CustomizationsBonus__itemTooltip

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CustomizationsBonus"
}

### holiday_ops.messenger.formatters.service_channel.CustomizationsBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CustomizationsBonus"
}

### holiday_ops.messenger.formatters.service_channel.CustomizationsBonus.compensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CustomizationsBonus"
}

### holiday_ops.messenger.formatters.service_channel.CustomizationsBonus.getC11nItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CustomizationsBonus"
}

### holiday_ops.messenger.formatters.service_channel.CustomizationsBonus.getCustomizations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CustomizationsBonus"
}

### holiday_ops.messenger.formatters.service_channel.CustomizationsBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CustomizationsBonus"
}

### holiday_ops.messenger.formatters.service_channel.CustomizationsBonus.getWrappedBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CustomizationsBonus"
}

### holiday_ops.messenger.formatters.service_channel.CustomizationsBonus.hasAnyCustomCompensations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CustomizationsBonus"
}

### holiday_ops.messenger.formatters.service_channel.CustomizationsBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.CustomizationsBonus"
}

### holiday_ops.messenger.formatters.service_channel.EOL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.messenger.formatters.service_channel.EconomicBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_EconomicBonusHelper__getBonuses", 
    "_EconomicBonusHelper__getBonusesDataByCounter", 
    "_EconomicBonusHelper__itemsCache", 
    "getBonusesDataByToken", 
    "getBonusesDataInventory", 
    "getMaxBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.messenger.formatters.service_channel.EconomicBonusHelper._EconomicBonusHelper__getBonuses

- Kind: method
- Signature: (cls, counts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.EconomicBonusHelper"
}

### holiday_ops.messenger.formatters.service_channel.EconomicBonusHelper._EconomicBonusHelper__getBonusesDataByCounter

- Kind: method
- Signature: (cls, counter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.EconomicBonusHelper"
}

### holiday_ops.messenger.formatters.service_channel.EconomicBonusHelper.getBonusesDataByToken

- Kind: method
- Signature: (cls, tokenID, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.EconomicBonusHelper"
}

### holiday_ops.messenger.formatters.service_channel.EconomicBonusHelper.getBonusesDataInventory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.EconomicBonusHelper"
}

### holiday_ops.messenger.formatters.service_channel.EconomicBonusHelper.getMaxBonuses

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.EconomicBonusHelper"
}

### holiday_ops.messenger.formatters.service_channel.GuestQuestTokenActionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "ANIM", 
    "DECORATION", 
    "STORY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_getGuestsActionQuests", 
    "_getTokensRewardCount", 
    "getAnimatedGuestQuests", 
    "getDecorationGuestQuests", 
    "getGuestNameByQuest", 
    "getGuestQuestByQuestID", 
    "getGuestsActionTokens", 
    "getHOGuestsQuestsConfig", 
    "getHOQuestsByGuest", 
    "getQuestActionToken", 
    "getQuestIndex", 
    "getQuestPrice", 
    "getQuestsIDs", 
    "getQuestsWithRewards", 
    "getStoryGuestQuests", 
    "hasAnyAvailableGuestQuest", 
    "hasQuestID", 
    "isQuestAvailable"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper._getGuestsActionQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper"
}

### holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper._getTokensRewardCount

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper"
}

### holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.getAnimatedGuestQuests

- Kind: method
- Signature: (cls, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper"
}

### holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.getDecorationGuestQuests

- Kind: method
- Signature: (cls, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper"
}

### holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.getGuestNameByQuest

- Kind: method
- Signature: (cls, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper"
}

### holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.getGuestQuestByQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper"
}

### holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.getGuestsActionTokens

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper"
}

### holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.getHOGuestsQuestsConfig

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper"
}

### holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.getHOQuestsByGuest

- Kind: method
- Signature: (cls, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper"
}

### holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.getQuestActionToken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper"
}

### holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.getQuestIndex

- Kind: method
- Signature: (cls, guestQuest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper"
}

### holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.getQuestPrice

- Kind: method
- Signature: (cls, guestQuest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper"
}

### holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.getQuestsIDs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper"
}

### holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.getQuestsWithRewards

- Kind: method
- Signature: (cls, tokenIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper"
}

### holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.getStoryGuestQuests

- Kind: method
- Signature: (cls, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper"
}

### holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.hasAnyAvailableGuestQuest

- Kind: method
- Signature: (cls, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper"
}

### holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.hasQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper"
}

### holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.isQuestAvailable

- Kind: method
- Signature: (cls, guestQuest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper"
}

### holiday_ops.messenger.formatters.service_channel.GuestsQuestsTokens

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ACTION_TOKEN_PREFIX", 
    "ECONOMIC_GUESTS_TOKENS", 
    "GUESTS_ALL", 
    "GUEST_A", 
    "GUEST_ALL_COMPLETED", 
    "GUEST_A_COMPLETED", 
    "GUEST_DEPENDENCIES", 
    "GUEST_TOKEN", 
    "TOKEN_SACK_OWNER", 
    "generateDefaultActionToken", 
    "getGuestCompletedTokenName", 
    "getUIActionIconID", 
    "isActionToken"
  ], 
  "bases": [
    "holiday_ops_common.settings.GuestsQuestsConsts"
  ]
}

### holiday_ops.messenger.formatters.service_channel.GuestsQuestsTokens.generateDefaultActionToken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.GuestsQuestsTokens"
}

### holiday_ops.messenger.formatters.service_channel.GuestsQuestsTokens.getGuestCompletedTokenName

- Kind: method
- Signature: (cls, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.GuestsQuestsTokens"
}

### holiday_ops.messenger.formatters.service_channel.GuestsQuestsTokens.getUIActionIconID

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.GuestsQuestsTokens"
}

### holiday_ops.messenger.formatters.service_channel.GuestsQuestsTokens.isActionToken

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.GuestsQuestsTokens"
}

### holiday_ops.messenger.formatters.service_channel.HOBattleResultsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_HOBattleResultsFormatter__celebritySceneController", 
    "_formatMessages", 
    "_getAdditionalBonusValue", 
    "getCelebrityMasteryRewardMessage", 
    "getCelebrityRewardsMessages"
  ], 
  "bases": [
    "messenger.formatters.service_channel.BattleResultsFormatter"
  ]
}

### holiday_ops.messenger.formatters.service_channel.HOBattleResultsFormatter._formatMessages

- Kind: method
- Signature: (self, message, arenaType, arenaCreateTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOBattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOBattleResultsFormatter._getAdditionalBonusValue

- Kind: method
- Signature: (self, detailedRewards, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOBattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOBattleResultsFormatter.getCelebrityMasteryRewardMessage

- Kind: method
- Signature: (self, fullRewardRawBonuses, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOBattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOBattleResultsFormatter.getCelebrityRewardsMessages

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOBattleResultsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOCelebrityGuestQuestRewardFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_HOCelebrityGuestQuestRewardFormatter__getPriorityLevel", 
    "_TEMPLATE_NAME", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### holiday_ops.messenger.formatters.service_channel.HOCelebrityGuestQuestRewardFormatter._HOCelebrityGuestQuestRewardFormatter__getPriorityLevel

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOCelebrityGuestQuestRewardFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOCelebrityGuestQuestRewardFormatter.format

- Kind: method
- Signature: (self, message, *auxData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOCelebrityGuestQuestRewardFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_CUSTOMIZATION_ORDER", 
    "_HOChallengeAchievesFormatter__getCustomizationOrder", 
    "_HOChallengeAchievesFormatter__makeQuestsAchieve", 
    "_SEPARATOR", 
    "_extractAchievements", 
    "_processHOCoinTokens", 
    "_processHOSealTokens", 
    "_processHOTankmanTokens", 
    "_processHOVariadicDiscount", 
    "_processTankmanToken", 
    "getFormattedAchieves"
  ], 
  "bases": [
    "holiday_ops.messenger.formatters.service_channel.HOQuestAchievesFormatter"
  ]
}

### holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter._HOChallengeAchievesFormatter__getCustomizationOrder

- Kind: method
- Signature: (cls, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter._HOChallengeAchievesFormatter__makeQuestsAchieve

- Kind: method
- Signature: (cls, key, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter._extractAchievements

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter._processHOCoinTokens

- Kind: method
- Signature: (cls, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter._processHOSealTokens

- Kind: method
- Signature: (cls, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter._processHOTankmanTokens

- Kind: method
- Signature: (cls, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter._processHOVariadicDiscount

- Kind: method
- Signature: (cls, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter._processTankmanToken

- Kind: method
- Signature: (cls, tokenName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOCollectingFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_HOCollectingFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### holiday_ops.messenger.formatters.service_channel.HOCollectingFormatter.format

- Kind: method
- Signature: (self, message, auxData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOCollectingFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOCollectionRewardFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_HOCollectionRewardFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### holiday_ops.messenger.formatters.service_channel.HOCollectionRewardFormatter.format

- Kind: method
- Signature: (self, message, auxData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOCollectionRewardFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOCurrency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "AMBER", 
    "CRYSTAL", 
    "EMERALD", 
    "IRON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.messenger.formatters.service_channel.HOCurrencyFinancialOperationFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_HOCurrencyFinancialOperationFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### holiday_ops.messenger.formatters.service_channel.HOCurrencyFinancialOperationFormatter.format

- Kind: method
- Signature: (self, message, auxData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOCurrencyFinancialOperationFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOErrorNotificationFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_HOErrorNotificationFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### holiday_ops.messenger.formatters.service_channel.HOErrorNotificationFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOErrorNotificationFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOEventFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getGuiSettings"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ClientSysMessageFormatter"
  ]
}

### holiday_ops.messenger.formatters.service_channel.HOEventFormatter._getGuiSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOEventFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOGFSMFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ClientSysMessageFormatter"
  ]
}

### holiday_ops.messenger.formatters.service_channel.HOGFSMFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOGFSMFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOGuestQuestCompletedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "formatRewards"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.messenger.formatters.service_channel.HOGuestQuestCompletedFormatter.formatRewards

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOGuestQuestCompletedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOInvoiceReceivedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_HOInvoiceReceivedFormatter__packToys", 
    "_composeOperations", 
    "getToysString"
  ], 
  "bases": [
    "messenger.formatters.service_channel.InvoiceReceivedFormatter"
  ]
}

### holiday_ops.messenger.formatters.service_channel.HOInvoiceReceivedFormatter._HOInvoiceReceivedFormatter__packToys

- Kind: method
- Signature: (data, template)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOInvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOInvoiceReceivedFormatter._composeOperations

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOInvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOInvoiceReceivedFormatter.getToysString

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOInvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOLootBoxSystemAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getFormattedAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.LootBoxSystemAchievesFormatter"
  ]
}

### holiday_ops.messenger.formatters.service_channel.HOLootBoxSystemAchievesFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOLootBoxSystemAchievesFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOQuestAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_processHOTokens", 
    "getFormattedAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

### holiday_ops.messenger.formatters.service_channel.HOQuestAchievesFormatter._processHOTokens

- Kind: method
- Signature: (cls, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOQuestAchievesFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOQuestAchievesFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOQuestAchievesFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOResourcesConvertedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_HOResourcesConvertedFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### holiday_ops.messenger.formatters.service_channel.HOResourcesConvertedFormatter.format

- Kind: method
- Signature: (self, message, auxData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOResourcesConvertedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOSackBoughtFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_HOSackBoughtFormatter__TEMPLATE_CREDITS", 
    "_HOSackBoughtFormatter__TEMPLATE_GOLD", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### holiday_ops.messenger.formatters.service_channel.HOSackBoughtFormatter.format

- Kind: method
- Signature: (self, message, auxData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.HOSackBoughtFormatter"
}

### holiday_ops.messenger.formatters.service_channel.HOTokenQuestsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.TokenQuestsFormatter"
  ]
}

### holiday_ops.messenger.formatters.service_channel.ICelebritySceneController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "completedDayQuestsMask", 
    "completedQuestsCount", 
    "fullyCompletedDayQuestsMask", 
    "fullyCompletedQuestsCount", 
    "hasNewCompletedQuests", 
    "isChallengeCompleted", 
    "isInChallengeView", 
    "marathonQuests", 
    "onEnterChallenge", 
    "onExitChallenge", 
    "onQuestsUpdated", 
    "quests", 
    "questsCount", 
    "tokens"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.messenger.formatters.service_channel.ICelebritySceneController.completedDayQuestsMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.service_channel.ICelebritySceneController"
}

### holiday_ops.messenger.formatters.service_channel.ICelebritySceneController.completedQuestsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.service_channel.ICelebritySceneController"
}

### holiday_ops.messenger.formatters.service_channel.ICelebritySceneController.fullyCompletedDayQuestsMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.service_channel.ICelebritySceneController"
}

### holiday_ops.messenger.formatters.service_channel.ICelebritySceneController.fullyCompletedQuestsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.service_channel.ICelebritySceneController"
}

### holiday_ops.messenger.formatters.service_channel.ICelebritySceneController.hasNewCompletedQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.service_channel.ICelebritySceneController"
}

### holiday_ops.messenger.formatters.service_channel.ICelebritySceneController.isChallengeCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.service_channel.ICelebritySceneController"
}

### holiday_ops.messenger.formatters.service_channel.ICelebritySceneController.isInChallengeView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.service_channel.ICelebritySceneController"
}

### holiday_ops.messenger.formatters.service_channel.ICelebritySceneController.marathonQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.service_channel.ICelebritySceneController"
}

### holiday_ops.messenger.formatters.service_channel.ICelebritySceneController.onEnterChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.ICelebritySceneController"
}

### holiday_ops.messenger.formatters.service_channel.ICelebritySceneController.onExitChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.ICelebritySceneController"
}

### holiday_ops.messenger.formatters.service_channel.ICelebritySceneController.quests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.service_channel.ICelebritySceneController"
}

### holiday_ops.messenger.formatters.service_channel.ICelebritySceneController.questsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.service_channel.ICelebritySceneController"
}

### holiday_ops.messenger.formatters.service_channel.ICelebritySceneController.tokens

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.service_channel.ICelebritySceneController"
}

### holiday_ops.messenger.formatters.service_channel.I_T

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "_InvoiceReceivedFormatter__DESTROY_PAIR_MODIFICATIONS_MSG_TEMPLATE", 
    "_InvoiceReceivedFormatter__INVALID_TYPE_ASSET", 
    "_InvoiceReceivedFormatter__assetHandlers", 
    "_InvoiceReceivedFormatter__auxMessagesHandlers", 
    "_InvoiceReceivedFormatter__blueprintsTemplateKeys", 
    "_InvoiceReceivedFormatter__currencyToInvoiceAsset", 
    "_InvoiceReceivedFormatter__eventsCache", 
    "_InvoiceReceivedFormatter__formatBlueprintsString", 
    "_InvoiceReceivedFormatter__getBerthsString", 
    "_InvoiceReceivedFormatter__getBlueprintContext", 
    "_InvoiceReceivedFormatter__getDiscardPairModificationsMsg", 
    "_InvoiceReceivedFormatter__getDossierString", 
    "_InvoiceReceivedFormatter__getEntitlementsString", 
    "_InvoiceReceivedFormatter__getFinOperationString", 
    "_InvoiceReceivedFormatter__getItemsString", 
    "_InvoiceReceivedFormatter__getL10nDescription", 
    "_InvoiceReceivedFormatter__getLootBoxString", 
    "_InvoiceReceivedFormatter__getMetaUrlData", 
    "_InvoiceReceivedFormatter__getPlatformCurrenciesString", 
    "_InvoiceReceivedFormatter__getPrestigePointsString", 
    "_InvoiceReceivedFormatter__getRankedBonusBattlesString", 
    "_InvoiceReceivedFormatter__getSlotsString", 
    "_InvoiceReceivedFormatter__getTankPremiumString", 
    "_InvoiceReceivedFormatter__getTankmenFreeXPString", 
    "_InvoiceReceivedFormatter__getTokensString", 
    "_InvoiceReceivedFormatter__getVehicleInfo", 
    "_InvoiceReceivedFormatter__getVehicleName", 
    "_InvoiceReceivedFormatter__goodiesCache", 
    "_InvoiceReceivedFormatter__messageTemplateKeys", 
    "_InvoiceReceivedFormatter__operationTemplateKeys", 
    "_InvoiceReceivedFormatter__prerocessRareAchievements", 
    "_InvoiceReceivedFormatter__processRentVehicleData", 
    "_InvoiceReceivedFormatter__purchaseCache", 
    "_InvoiceReceivedFormatter__waitForSyncData", 
    "_composeOperations", 
    "_formatAmount", 
    "_formatData", 
    "_formatPurchase", 
    "_getCompensationString", 
    "_getCustomizationCompensationString", 
    "_getMessageTemplateKey", 
    "_getOperationTimeString", 
    "_getVehicleNames", 
    "_processCompensations", 
    "canBeEmpty", 
    "format", 
    "getBlueprintString", 
    "getCustomizationCompensationString", 
    "getEnhancementsString", 
    "getEntitlementsString", 
    "getGoodiesString", 
    "getInvoiceDataAuxMessages", 
    "getRankedBonusBattlesString", 
    "getTankmenString", 
    "getVehiclesCompensationString", 
    "getVehiclesString"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter"
  ]
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__formatBlueprintsString

- Kind: method
- Signature: (cls, fragmentType, count, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getBerthsString

- Kind: method
- Signature: (cls, berths)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getBlueprintContext

- Kind: method
- Signature: (cls, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getDiscardPairModificationsMsg

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getDossierString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getEntitlementsString

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getFinOperationString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getItemsString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getL10nDescription

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getLootBoxString

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getMetaUrlData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getPlatformCurrenciesString

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getPrestigePointsString

- Kind: method
- Signature: (cls, prestigePoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getRankedBonusBattlesString

- Kind: method
- Signature: (self, persistentBattles, dailyBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getSlotsString

- Kind: method
- Signature: (cls, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getTankPremiumString

- Kind: method
- Signature: (cls, expireTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getTankmenFreeXPString

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getTokensString

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getVehicleInfo

- Kind: method
- Signature: (cls, vehData, isWithdrawn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getVehicleName

- Kind: method
- Signature: (cls, vehCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__prerocessRareAchievements

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__processRentVehicleData

- Kind: method
- Signature: (rentData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__waitForSyncData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._composeOperations

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._formatAmount

- Kind: method
- Signature: (self, assetType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._formatData

- Kind: method
- Signature: (self, assetType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._formatPurchase

- Kind: method
- Signature: (self, assetType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._getCompensationString

- Kind: method
- Signature: (cls, compensationMoney, strItemNames, htmlTplPostfix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._getCustomizationCompensationString

- Kind: method
- Signature: (cls, compensationMoney, strItemType, strItemName, amount, htmlTplPostfix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._getMessageTemplateKey

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._getOperationTimeString

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._getVehicleNames

- Kind: method
- Signature: (cls, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._processCompensations

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter.canBeEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter.getBlueprintString

- Kind: method
- Signature: (cls, blueprints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter.getCustomizationCompensationString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter.getEnhancementsString

- Kind: method
- Signature: (cls, enhancements)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter.getEntitlementsString

- Kind: method
- Signature: (entitlements)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter.getGoodiesString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter.getInvoiceDataAuxMessages

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter.getRankedBonusBattlesString

- Kind: method
- Signature: (persistentBattles, dailyBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter.getTankmenString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter.getVehiclesCompensationString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter.getVehiclesString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.LootBoxSystemAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BULLET", 
    "_LootBoxSystemAchievesFormatter__getLootBoxString", 
    "_LootBoxSystemAchievesFormatter__itemsCache", 
    "_processTokens", 
    "formatQuestAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

### holiday_ops.messenger.formatters.service_channel.LootBoxSystemAchievesFormatter._LootBoxSystemAchievesFormatter__getLootBoxString

- Kind: method
- Signature: (cls, token, tokenData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.LootBoxSystemAchievesFormatter"
}

### holiday_ops.messenger.formatters.service_channel.LootBoxSystemAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.LootBoxSystemAchievesFormatter"
}

### holiday_ops.messenger.formatters.service_channel.LootBoxSystemAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.LootBoxSystemAchievesFormatter"
}

### holiday_ops.messenger.formatters.service_channel.MASTERY_CHALLENGE_DISCOUNT_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### holiday_ops.messenger.formatters.service_channel.MasteryPurchasedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_MasteryPurchasedFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### holiday_ops.messenger.formatters.service_channel.MasteryPurchasedFormatter.format

- Kind: method
- Signature: (self, message, auxData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.MasteryPurchasedFormatter"
}

### holiday_ops.messenger.formatters.service_channel.MessageData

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

### holiday_ops.messenger.formatters.service_channel.MessageData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.MessageData"
}

### holiday_ops.messenger.formatters.service_channel.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.MessageData"
}

### holiday_ops.messenger.formatters.service_channel.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.MessageData"
}

### holiday_ops.messenger.formatters.service_channel.MessageData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.service_channel.MessageData"
}

### holiday_ops.messenger.formatters.service_channel.MessageData.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.service_channel.MessageData"
}

### holiday_ops.messenger.formatters.service_channel.NotificationGuiSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_NotificationGuiSettings__customEvent", 
    "_NotificationGuiSettings__validate", 
    "auxData", 
    "decorator", 
    "getCustomEvent", 
    "groupID", 
    "isAlert", 
    "isNotify", 
    "lifeTime", 
    "messageSubtype", 
    "messageType", 
    "onlyNCList", 
    "onlyPopUp", 
    "priorityLevel", 
    "setCustomEvent", 
    "showAt"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.messenger.formatters.service_channel.NotificationGuiSettings._NotificationGuiSettings__validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.NotificationGuiSettings"
}

### holiday_ops.messenger.formatters.service_channel.NotificationGuiSettings.getCustomEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.NotificationGuiSettings"
}

### holiday_ops.messenger.formatters.service_channel.NotificationGuiSettings.setCustomEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.NotificationGuiSettings"
}

### holiday_ops.messenger.formatters.service_channel.NotificationPriorityLevel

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

### holiday_ops.messenger.formatters.service_channel.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.NotificationPriorityLevel"
}

### holiday_ops.messenger.formatters.service_channel.PetItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "getActivePetID", 
    "getCurrentNameId", 
    "getDefaultNameId", 
    "getIsDefaultNameLocked", 
    "getPetBreed", 
    "getPetName", 
    "getPetType", 
    "getPetsConfig", 
    "lobbyContext", 
    "petController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.messenger.formatters.service_channel.PetItem.getActivePetID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.PetItem"
}

### holiday_ops.messenger.formatters.service_channel.PetItem.getCurrentNameId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.PetItem"
}

### holiday_ops.messenger.formatters.service_channel.PetItem.getDefaultNameId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.PetItem"
}

### holiday_ops.messenger.formatters.service_channel.PetItem.getIsDefaultNameLocked

- Kind: method
- Signature: (cls, petId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.PetItem"
}

### holiday_ops.messenger.formatters.service_channel.PetItem.getPetBreed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.PetItem"
}

### holiday_ops.messenger.formatters.service_channel.PetItem.getPetName

- Kind: method
- Signature: (cls, nameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.PetItem"
}

### holiday_ops.messenger.formatters.service_channel.PetItem.getPetType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.PetItem"
}

### holiday_ops.messenger.formatters.service_channel.PetItem.getPetsConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.PetItem"
}

### holiday_ops.messenger.formatters.service_channel.PetsBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_QuestAchievesFormatter__extractBadges", 
    "_QuestAchievesFormatter__extractPets", 
    "_QuestAchievesFormatter__goodiesCache", 
    "_QuestAchievesFormatter__lobbyContext", 
    "_QuestAchievesFormatter__lootboxSystem", 
    "_QuestAchievesFormatter__makeQuestsAchieve", 
    "_SEPARATOR", 
    "_c11nService", 
    "_extractAchievements", 
    "_itemsCache", 
    "_processDogTags", 
    "_processLootBoxToken", 
    "_processTokens", 
    "formatQuestAchieves", 
    "getFormattedAchieves"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractPets

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve

- Kind: method
- Signature: (cls, key, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter._extractAchievements

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter._processDogTags

- Kind: method
- Signature: (cls, dogTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter._processLootBoxToken

- Kind: method
- Signature: (cls, tokenID, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter"
}

### holiday_ops.messenger.formatters.service_channel.RECRUIT_TMAN_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### holiday_ops.messenger.formatters.service_channel.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### holiday_ops.messenger.formatters.service_channel.SackBundleRewardsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SackBundleRewardsFormatter__TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### holiday_ops.messenger.formatters.service_channel.SackBundleRewardsFormatter.format

- Kind: method
- Signature: (self, message, auxData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.SackBundleRewardsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.ServiceChannelFormatter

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

### holiday_ops.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### holiday_ops.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### holiday_ops.messenger.formatters.service_channel.ServiceChannelFormatter.format

- Kind: method
- Signature: (self, data, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### holiday_ops.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### holiday_ops.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.ServiceChannelFormatter"
}

### holiday_ops.messenger.formatters.service_channel.TOKEN_VARIADIC_DISCOUNT_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### holiday_ops.messenger.formatters.service_channel.TOY_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.messenger.formatters.service_channel.TokenQuestsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_TokenQuestsFormatter__MESSAGE_TEMPLATE", 
    "_TokenQuestsFormatter__collectSubFormatters", 
    "_TokenQuestsFormatter__eventsCache", 
    "_TokenQuestsFormatter__formatSimpleTokenQuests", 
    "_TokenQuestsFormatter__processMetaActions", 
    "canBeEmpty", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter"
  ]
}

### holiday_ops.messenger.formatters.service_channel.TokenQuestsFormatter._TokenQuestsFormatter__collectSubFormatters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.TokenQuestsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.TokenQuestsFormatter._TokenQuestsFormatter__formatSimpleTokenQuests

- Kind: method
- Signature: (self, message, questIDs, popUps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.TokenQuestsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.TokenQuestsFormatter._TokenQuestsFormatter__processMetaActions

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.TokenQuestsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.TokenQuestsFormatter.canBeEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.TokenQuestsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.TokenQuestsFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.TokenQuestsFormatter"
}

### holiday_ops.messenger.formatters.service_channel.VariadicDiscount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_VariadicDiscount__getVehicleDiscounts", 
    "_itemsCache", 
    "getDiscountValue", 
    "getID", 
    "getSelectedVehicle", 
    "getTankLevel", 
    "getVehiclesByDiscount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.messenger.formatters.service_channel.VariadicDiscount._VariadicDiscount__getVehicleDiscounts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VariadicDiscount"
}

### holiday_ops.messenger.formatters.service_channel.VariadicDiscount.getDiscountValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VariadicDiscount"
}

### holiday_ops.messenger.formatters.service_channel.VariadicDiscount.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VariadicDiscount"
}

### holiday_ops.messenger.formatters.service_channel.VariadicDiscount.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VariadicDiscount"
}

### holiday_ops.messenger.formatters.service_channel.VariadicDiscount.getTankLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VariadicDiscount"
}

### holiday_ops.messenger.formatters.service_channel.VariadicDiscount.getVehiclesByDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VariadicDiscount"
}

### holiday_ops.messenger.formatters.service_channel.VehiclesBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "VEHICLES_BONUS", 
    "_VehiclesBonus__getCommonAwardsVOs", 
    "_VehiclesBonus__getVehicleVO", 
    "_getWrappedBonusList", 
    "checkIsCompensatedVehicle", 
    "compensation", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getIcon", 
    "getIconLabel", 
    "getRentBattles", 
    "getRentCycle", 
    "getRentDays", 
    "getRentInfo", 
    "getRentSeason", 
    "getRentWins", 
    "getTmanRoleLevel", 
    "getTooltipIcon", 
    "getVehicles", 
    "getVehiclesCrewBonuses", 
    "isNonZeroCompensation", 
    "isRentVehicle", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### holiday_ops.messenger.formatters.service_channel.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VehiclesBonus"
}

### holiday_ops.messenger.formatters.service_channel.VehiclesBonus._VehiclesBonus__getVehicleVO

- Kind: method
- Signature: (self, vehicle, vehicleInfo, iconGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VehiclesBonus"
}

### holiday_ops.messenger.formatters.service_channel.VehiclesBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VehiclesBonus"
}

### holiday_ops.messenger.formatters.service_channel.VehiclesBonus.checkIsCompensatedVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VehiclesBonus"
}

### holiday_ops.messenger.formatters.service_channel.VehiclesBonus.compensation

- Kind: method
- Signature: (self, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VehiclesBonus"
}

### holiday_ops.messenger.formatters.service_channel.VehiclesBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VehiclesBonus"
}

### holiday_ops.messenger.formatters.service_channel.VehiclesBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VehiclesBonus"
}

### holiday_ops.messenger.formatters.service_channel.VehiclesBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VehiclesBonus"
}

### holiday_ops.messenger.formatters.service_channel.VehiclesBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VehiclesBonus"
}

### holiday_ops.messenger.formatters.service_channel.VehiclesBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VehiclesBonus"
}

### holiday_ops.messenger.formatters.service_channel.VehiclesBonus.getRentBattles

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VehiclesBonus"
}

### holiday_ops.messenger.formatters.service_channel.VehiclesBonus.getRentCycle

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VehiclesBonus"
}

### holiday_ops.messenger.formatters.service_channel.VehiclesBonus.getRentDays

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VehiclesBonus"
}

### holiday_ops.messenger.formatters.service_channel.VehiclesBonus.getRentInfo

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VehiclesBonus"
}

### holiday_ops.messenger.formatters.service_channel.VehiclesBonus.getRentSeason

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VehiclesBonus"
}

### holiday_ops.messenger.formatters.service_channel.VehiclesBonus.getRentWins

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VehiclesBonus"
}

### holiday_ops.messenger.formatters.service_channel.VehiclesBonus.getTmanRoleLevel

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VehiclesBonus"
}

### holiday_ops.messenger.formatters.service_channel.VehiclesBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VehiclesBonus"
}

### holiday_ops.messenger.formatters.service_channel.VehiclesBonus.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VehiclesBonus"
}

### holiday_ops.messenger.formatters.service_channel.VehiclesBonus.getVehiclesCrewBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VehiclesBonus"
}

### holiday_ops.messenger.formatters.service_channel.VehiclesBonus.isNonZeroCompensation

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VehiclesBonus"
}

### holiday_ops.messenger.formatters.service_channel.VehiclesBonus.isRentVehicle

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VehiclesBonus"
}

### holiday_ops.messenger.formatters.service_channel.VehiclesBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.service_channel.VehiclesBonus"
}

### holiday_ops.messenger.formatters.service_channel._extendCustomizationData

- Kind: function
- Signature: (newData, extendable, htmlTplPostfix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.messenger.formatters.service_channel._getAchievementsFromQuestData

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.messenger.formatters.service_channel._getEconomicBonusSortOrder

- Kind: function
- Signature: (bonusItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.messenger.formatters.service_channel._getToys

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.messenger.formatters.service_channel.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.messenger.formatters.service_channel.getBWFormatter

- Kind: function
- Signature: (currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.messenger.formatters.service_channel.getCoinToken

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.messenger.formatters.service_channel.getHORecruitInfo

- Kind: function
- Signature: (recruitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.messenger.formatters.service_channel.getMasteryBonus

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.messenger.formatters.service_channel.getMergedBonusesFromDicts

- Kind: function
- Signature: (bonusesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.messenger.formatters.service_channel.getRewardCelebrityQuests

- Kind: function
- Signature: (fullReward=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.messenger.formatters.service_channel.getSackOwnerLevel

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.messenger.formatters.service_channel.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.messenger.formatters.service_channel.toPrettySingleBonusValue

- Kind: function
- Signature: (value)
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

- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getBrProgressionTokenQuestBonus (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getCoinsQuestBonus (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__getRestBonusXPFactor (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeAchievementsAndBadgesStrings (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRCoinString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBRProgressionTokenString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeBattlePassProgressionString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCommendationsString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCreditsExString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeCurrencyString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeFLModifierString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeGoldString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingMsgCtx (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeMapsTrainingRewardsMsg (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makePiggyBankString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeQuestsAchieve (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedBonusString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeRankedFlowStrings (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeSTPCoinString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeVehicleLockString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._BattleResultsFormatter__makeXpExString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._formatMessages (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._getAdditionalBonusValue (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._getBattleResultsKey (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._getBattleTypeDescr (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._getFairplayData (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter._prepareFormatData (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter.isNotify (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.BattleResultsFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.getFullQuestIDSortKey (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.getFullQuestInfo (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.getFullQuestOrderInfo (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.getTypeFromFullQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.isBattleQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.isCelebrityFullQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.isDayQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.isRerollQuestsID (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.isRewardQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.makeQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.makeQuestIDFromDigits (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.makeQuestRerollToken (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CelebrityQuestTokenParts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.ClientSysMessageFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.ClientSysMessageFormatter._getGuiSettings (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.ClientSysMessageFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.ClientSysMessageFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.ClientSysMessageFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.Currency — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.Currency.convertExternal (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.Currency — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.Currency.currencyExternalName (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.Currency — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.Currency.currencyInternalName (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.CustomizationsBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CustomizationsBonus._CustomizationsBonus__getCommonAwardsVOs (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CustomizationsBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CustomizationsBonus._CustomizationsBonus__getItemTypeStr (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CustomizationsBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CustomizationsBonus._CustomizationsBonus__itemTooltip (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CustomizationsBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CustomizationsBonus._getWrappedBonusList (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CustomizationsBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CustomizationsBonus.compensation (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CustomizationsBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CustomizationsBonus.getC11nItem (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CustomizationsBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CustomizationsBonus.getCustomizations (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CustomizationsBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CustomizationsBonus.getList (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CustomizationsBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CustomizationsBonus.getWrappedBonus (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CustomizationsBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CustomizationsBonus.hasAnyCustomCompensations (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CustomizationsBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.CustomizationsBonus.wrapToItemsPack (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.CustomizationsBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.EconomicBonusHelper — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.EconomicBonusHelper._EconomicBonusHelper__getBonuses (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.EconomicBonusHelper — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.EconomicBonusHelper._EconomicBonusHelper__getBonusesDataByCounter (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.EconomicBonusHelper — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.EconomicBonusHelper.getBonusesDataByToken (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.EconomicBonusHelper — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.EconomicBonusHelper.getBonusesDataInventory (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.EconomicBonusHelper — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.EconomicBonusHelper.getMaxBonuses (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.EconomicBonusHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.GuestQuestTokenActionType — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper._getGuestsActionQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper._getTokensRewardCount (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.getAnimatedGuestQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.getDecorationGuestQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.getGuestNameByQuest (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.getGuestQuestByQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.getGuestsActionTokens (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.getHOGuestsQuestsConfig (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.getHOQuestsByGuest (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.getQuestActionToken (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.getQuestIndex (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.getQuestPrice (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.getQuestsIDs (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.getQuestsWithRewards (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.getStoryGuestQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.hasAnyAvailableGuestQuest (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.hasQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper.isQuestAvailable (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.GuestsQuestsConfigHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.GuestsQuestsTokens.generateDefaultActionToken (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.GuestsQuestsTokens.getGuestCompletedTokenName (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.GuestsQuestsTokens.getUIActionIconID (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.GuestsQuestsTokens.isActionToken (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.GuestsQuestsTokens — INHERITS → holiday_ops_common.settings.GuestsQuestsConsts (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.HOBattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOBattleResultsFormatter._formatMessages (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOBattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOBattleResultsFormatter._getAdditionalBonusValue (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOBattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOBattleResultsFormatter.getCelebrityMasteryRewardMessage (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOBattleResultsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOBattleResultsFormatter.getCelebrityRewardsMessages (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOBattleResultsFormatter — INHERITS → messenger.formatters.service_channel.BattleResultsFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.HOCelebrityGuestQuestRewardFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOCelebrityGuestQuestRewardFormatter._HOCelebrityGuestQuestRewardFormatter__getPriorityLevel (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOCelebrityGuestQuestRewardFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOCelebrityGuestQuestRewardFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOCelebrityGuestQuestRewardFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter._HOChallengeAchievesFormatter__getCustomizationOrder (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter._HOChallengeAchievesFormatter__makeQuestsAchieve (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter._extractAchievements (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter._processHOCoinTokens (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter._processHOSealTokens (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter._processHOTankmanTokens (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter._processHOVariadicDiscount (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter._processTankmanToken (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOChallengeAchievesFormatter — INHERITS → holiday_ops.messenger.formatters.service_channel.HOQuestAchievesFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.HOCollectingFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOCollectingFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOCollectingFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.HOCollectionRewardFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOCollectionRewardFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOCollectionRewardFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.HOCurrencyFinancialOperationFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOCurrencyFinancialOperationFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOCurrencyFinancialOperationFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.HOCurrency — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.HOErrorNotificationFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOErrorNotificationFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOErrorNotificationFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.HOEventFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOEventFormatter._getGuiSettings (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOEventFormatter — INHERITS → messenger.formatters.service_channel.ClientSysMessageFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.HOGFSMFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOGFSMFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOGFSMFormatter — INHERITS → messenger.formatters.service_channel.ClientSysMessageFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.HOGuestQuestCompletedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOGuestQuestCompletedFormatter.formatRewards (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOGuestQuestCompletedFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.HOInvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOInvoiceReceivedFormatter._HOInvoiceReceivedFormatter__packToys (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOInvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOInvoiceReceivedFormatter._composeOperations (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOInvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOInvoiceReceivedFormatter.getToysString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOInvoiceReceivedFormatter — INHERITS → messenger.formatters.service_channel.InvoiceReceivedFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.HOLootBoxSystemAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOLootBoxSystemAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOLootBoxSystemAchievesFormatter — INHERITS → messenger.formatters.service_channel.LootBoxSystemAchievesFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.HOQuestAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOQuestAchievesFormatter._processHOTokens (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOQuestAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOQuestAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOQuestAchievesFormatter — INHERITS → messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.HOResourcesConvertedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOResourcesConvertedFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOResourcesConvertedFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.HOSackBoughtFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.HOSackBoughtFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.HOSackBoughtFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.HOTokenQuestsFormatter — INHERITS → messenger.formatters.service_channel.TokenQuestsFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.ICelebritySceneController — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.ICelebritySceneController.onEnterChallenge (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.ICelebritySceneController — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.ICelebritySceneController.onExitChallenge (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.service_channel.ICelebritySceneController.completedDayQuestsMask (Runtime property descriptor)
- holiday_ops.messenger.formatters.service_channel.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.service_channel.ICelebritySceneController.completedQuestsCount (Runtime property descriptor)
- holiday_ops.messenger.formatters.service_channel.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.service_channel.ICelebritySceneController.fullyCompletedDayQuestsMask (Runtime property descriptor)
- holiday_ops.messenger.formatters.service_channel.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.service_channel.ICelebritySceneController.fullyCompletedQuestsCount (Runtime property descriptor)
- holiday_ops.messenger.formatters.service_channel.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.service_channel.ICelebritySceneController.hasNewCompletedQuests (Runtime property descriptor)
- holiday_ops.messenger.formatters.service_channel.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.service_channel.ICelebritySceneController.isChallengeCompleted (Runtime property descriptor)
- holiday_ops.messenger.formatters.service_channel.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.service_channel.ICelebritySceneController.isInChallengeView (Runtime property descriptor)
- holiday_ops.messenger.formatters.service_channel.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.service_channel.ICelebritySceneController.marathonQuests (Runtime property descriptor)
- holiday_ops.messenger.formatters.service_channel.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.service_channel.ICelebritySceneController.quests (Runtime property descriptor)
- holiday_ops.messenger.formatters.service_channel.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.service_channel.ICelebritySceneController.questsCount (Runtime property descriptor)
- holiday_ops.messenger.formatters.service_channel.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.service_channel.ICelebritySceneController.tokens (Runtime property descriptor)
- holiday_ops.messenger.formatters.service_channel.ICelebritySceneController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__formatBlueprintsString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getBerthsString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getBlueprintContext (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getDiscardPairModificationsMsg (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getDossierString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getEntitlementsString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getFinOperationString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getItemsString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getL10nDescription (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getLootBoxString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getMetaUrlData (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getPlatformCurrenciesString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getPrestigePointsString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getRankedBonusBattlesString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getSlotsString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getTankPremiumString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getTankmenFreeXPString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getTokensString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getVehicleInfo (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__getVehicleName (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__prerocessRareAchievements (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__processRentVehicleData (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._InvoiceReceivedFormatter__waitForSyncData (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._composeOperations (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._formatAmount (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._formatData (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._formatPurchase (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._getCompensationString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._getCustomizationCompensationString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._getMessageTemplateKey (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._getOperationTimeString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._getVehicleNames (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter._processCompensations (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter.canBeEmpty (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter.getBlueprintString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter.getCustomizationCompensationString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter.getEnhancementsString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter.getEntitlementsString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter.getGoodiesString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter.getInvoiceDataAuxMessages (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter.getRankedBonusBattlesString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter.getTankmenString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter.getVehiclesCompensationString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter.getVehiclesString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.InvoiceReceivedFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.LootBoxSystemAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.LootBoxSystemAchievesFormatter._LootBoxSystemAchievesFormatter__getLootBoxString (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.LootBoxSystemAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.LootBoxSystemAchievesFormatter._processTokens (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.LootBoxSystemAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.LootBoxSystemAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.LootBoxSystemAchievesFormatter — INHERITS → messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.MasteryPurchasedFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.MasteryPurchasedFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.MasteryPurchasedFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.MessageData._asdict (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.MessageData._make (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.MessageData._replace (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.MessageData — DECLARES_PROPERTY → holiday_ops.messenger.formatters.service_channel.MessageData.data (Runtime property descriptor)
- holiday_ops.messenger.formatters.service_channel.MessageData — DECLARES_PROPERTY → holiday_ops.messenger.formatters.service_channel.MessageData.settings (Runtime property descriptor)
- holiday_ops.messenger.formatters.service_channel.MessageData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.NotificationGuiSettings — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.NotificationGuiSettings._NotificationGuiSettings__validate (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.NotificationGuiSettings — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.NotificationGuiSettings.getCustomEvent (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.NotificationGuiSettings — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.NotificationGuiSettings.setCustomEvent (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.NotificationGuiSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.NotificationPriorityLevel — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.PetItem — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.PetItem.getActivePetID (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.PetItem — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.PetItem.getCurrentNameId (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.PetItem — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.PetItem.getDefaultNameId (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.PetItem — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.PetItem.getIsDefaultNameLocked (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.PetItem — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.PetItem.getPetBreed (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.PetItem — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.PetItem.getPetName (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.PetItem — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.PetItem.getPetType (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.PetItem — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.PetItem.getPetsConfig (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.PetItem — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.PetsBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__extractPets (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter._extractAchievements (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter._processDogTags (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter._processLootBoxToken (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter._processTokens (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.QuestAchievesFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.SCH_CLIENT_MSG_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.SCH_CLIENT_MSG_TYPE — INHERITS → messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.SackBundleRewardsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.SackBundleRewardsFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.SackBundleRewardsFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.ServiceChannelFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.ServiceChannelFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.TokenQuestsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.TokenQuestsFormatter._TokenQuestsFormatter__collectSubFormatters (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.TokenQuestsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.TokenQuestsFormatter._TokenQuestsFormatter__formatSimpleTokenQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.TokenQuestsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.TokenQuestsFormatter._TokenQuestsFormatter__processMetaActions (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.TokenQuestsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.TokenQuestsFormatter.canBeEmpty (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.TokenQuestsFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.TokenQuestsFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.TokenQuestsFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.VariadicDiscount — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VariadicDiscount._VariadicDiscount__getVehicleDiscounts (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VariadicDiscount — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VariadicDiscount.getDiscountValue (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VariadicDiscount — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VariadicDiscount.getID (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VariadicDiscount — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VariadicDiscount.getSelectedVehicle (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VariadicDiscount — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VariadicDiscount.getTankLevel (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VariadicDiscount — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VariadicDiscount.getVehiclesByDiscount (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VariadicDiscount — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel.VehiclesBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VehiclesBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VehiclesBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VehiclesBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VehiclesBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VehiclesBonus.compensation (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VehiclesBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VehiclesBonus.format (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VehiclesBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VehiclesBonus.formatValue (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VehiclesBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VehiclesBonus.formattedList (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VehiclesBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VehiclesBonus.getIcon (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VehiclesBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VehiclesBonus.getIconLabel (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VehiclesBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VehiclesBonus.getRentBattles (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VehiclesBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VehiclesBonus.getRentCycle (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VehiclesBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VehiclesBonus.getRentDays (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VehiclesBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VehiclesBonus.getRentInfo (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VehiclesBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VehiclesBonus.getRentSeason (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VehiclesBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VehiclesBonus.getRentWins (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VehiclesBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VehiclesBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VehiclesBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VehiclesBonus.getVehicles (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VehiclesBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VehiclesBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VehiclesBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VehiclesBonus — DECLARES_METHOD → holiday_ops.messenger.formatters.service_channel.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- holiday_ops.messenger.formatters.service_channel.VehiclesBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- holiday_ops.messenger.formatters.service_channel — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- holiday_ops.messenger.formatters.service_channel — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- holiday_ops.messenger.formatters.service_channel — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- holiday_ops.messenger.formatters.service_channel — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.messenger.formatters.service_channel — IMPORTS → holiday_ops_common.items.collectibles (Runtime module namespace reference)
- holiday_ops.messenger.formatters.service_channel — IMPORTS → items.vehicles (Runtime module namespace reference)
- holiday_ops.messenger.formatters.service_channel — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:22Z | runtime_introspection | Read-only REPL inventory: 313 symbols and 298 relationships.
