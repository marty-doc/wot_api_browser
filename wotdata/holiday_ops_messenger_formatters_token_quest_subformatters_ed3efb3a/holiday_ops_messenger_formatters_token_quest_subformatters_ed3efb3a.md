# holiday_ops.messenger.formatters.token_quest_subformatters runtime API

- Module: holiday_ops.messenger.formatters.token_quest_subformatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:22Z
- Symbols: 191
- Resources: 0

## Runtime symbols

### holiday_ops.messenger.formatters.token_quest_subformatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "AsyncTokenQuestsSubFormatter", 
    "CelebrityQuestTokenParts", 
    "ChallengeProgressionRewardFormatter", 
    "HOChallengeAchievesFormatter", 
    "HOLevelUpRewardFormatter", 
    "HOPiggyBankRewardFormatter", 
    "HOQuestAchievesFormatter", 
    "HO_LEVEL_PREFIX", 
    "HO_PIGGY_BANK_MARATHON_PREFIX", 
    "ICelebritySceneController", 
    "IEventsCache", 
    "IHolidayOpsController", 
    "MAX_ATMOSPHERE_LVL", 
    "MessageData", 
    "NotificationPriorityLevel", 
    "R", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "defaultdict", 
    "dependency", 
    "g_settings", 
    "getRewardsForQuests", 
    "int2roman", 
    "isRomanNumberForbidden", 
    "re"
  ]
}

### holiday_ops.messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts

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

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.getFullQuestIDSortKey

- Kind: method
- Signature: (cls, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.getFullQuestInfo

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.getFullQuestOrderInfo

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.getTypeFromFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.isBattleQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.isCelebrityFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.isDayQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.isRerollQuestsID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.isRewardQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeQuestID

- Kind: method
- Signature: (cls, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeQuestIDFromDigits

- Kind: method
- Signature: (cls, typeNum, questNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeQuestRerollToken

- Kind: method
- Signature: (cls, questInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID

- Kind: method
- Signature: (cls, questID, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.ChallengeProgressionRewardFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ChallengeProgressionRewardFormatter__MARATHON_MASTERY_PREFIX", 
    "_ChallengeProgressionRewardFormatter__MESSAGE_TEMPLATE", 
    "_ChallengeProgressionRewardFormatter__QUEST_PREFIX", 
    "_ChallengeProgressionRewardFormatter__celebritySceneController", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

### holiday_ops.messenger.formatters.token_quest_subformatters.ChallengeProgressionRewardFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ChallengeProgressionRewardFormatter"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.ChallengeProgressionRewardFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ChallengeProgressionRewardFormatter"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter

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

### holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._HOChallengeAchievesFormatter__getCustomizationOrder

- Kind: method
- Signature: (cls, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._HOChallengeAchievesFormatter__makeQuestsAchieve

- Kind: method
- Signature: (cls, key, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._extractAchievements

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._processHOCoinTokens

- Kind: method
- Signature: (cls, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._processHOSealTokens

- Kind: method
- Signature: (cls, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._processHOTankmanTokens

- Kind: method
- Signature: (cls, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._processHOVariadicDiscount

- Kind: method
- Signature: (cls, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._processTankmanToken

- Kind: method
- Signature: (cls, tokenName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_deleteColorAndFontAccentuation", 
    "_eventsCache", 
    "_getTemplateName", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

### holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter._deleteColorAndFontAccentuation

- Kind: method
- Signature: (cls, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter._getTemplateName

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.HOPiggyBankRewardFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_eventsCache", 
    "_hoController", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

### holiday_ops.messenger.formatters.token_quest_subformatters.HOPiggyBankRewardFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOPiggyBankRewardFormatter"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.HOPiggyBankRewardFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOPiggyBankRewardFormatter"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.HOQuestAchievesFormatter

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

### holiday_ops.messenger.formatters.token_quest_subformatters.HOQuestAchievesFormatter._processHOTokens

- Kind: method
- Signature: (cls, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOQuestAchievesFormatter"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.HOQuestAchievesFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOQuestAchievesFormatter"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.HO_LEVEL_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.HO_PIGGY_BANK_MARATHON_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController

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

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.completedDayQuestsMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.completedQuestsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.fullyCompletedDayQuestsMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.fullyCompletedQuestsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.hasNewCompletedQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.isChallengeCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.isInChallengeView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.marathonQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.onEnterChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.onExitChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.quests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.questsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.tokens

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache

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

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.MAX_ATMOSPHERE_LVL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.MessageData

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

### holiday_ops.messenger.formatters.token_quest_subformatters.MessageData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.MessageData"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.MessageData"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.MessageData"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.MessageData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.MessageData"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.MessageData.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.MessageData"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel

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

### holiday_ops.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.messenger.formatters.token_quest_subformatters.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.messenger.formatters.token_quest_subformatters.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### holiday_ops.messenger.formatters.token_quest_subformatters.getRewardsForQuests

- Kind: function
- Signature: (message, questIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.messenger.formatters.token_quest_subformatters.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.messenger.formatters.token_quest_subformatters.isRomanNumberForbidden

- Kind: function
- Signature: ()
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

- holiday_ops.messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter — INHERITS → messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.getFullQuestIDSortKey (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.getFullQuestInfo (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.getFullQuestOrderInfo (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.getTypeFromFullQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.isBattleQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.isCelebrityFullQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.isDayQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.isRerollQuestsID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.isRewardQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeQuestIDFromDigits (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeQuestRerollToken (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.ChallengeProgressionRewardFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.ChallengeProgressionRewardFormatter._isQuestOfThisGroup (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.ChallengeProgressionRewardFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.ChallengeProgressionRewardFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.ChallengeProgressionRewardFormatter — INHERITS → messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._HOChallengeAchievesFormatter__getCustomizationOrder (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._HOChallengeAchievesFormatter__makeQuestsAchieve (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._extractAchievements (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._processHOCoinTokens (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._processHOSealTokens (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._processHOTankmanTokens (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._processHOVariadicDiscount (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._processTankmanToken (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter — INHERITS → holiday_ops.messenger.formatters.service_channel.HOQuestAchievesFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter._deleteColorAndFontAccentuation (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter._getTemplateName (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter._isQuestOfThisGroup (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter — INHERITS → messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOPiggyBankRewardFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.HOPiggyBankRewardFormatter._isQuestOfThisGroup (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOPiggyBankRewardFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.HOPiggyBankRewardFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOPiggyBankRewardFormatter — INHERITS → messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOQuestAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.HOQuestAchievesFormatter._processHOTokens (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOQuestAchievesFormatter — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.HOQuestAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOQuestAchievesFormatter — INHERITS → messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.onEnterChallenge (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.onExitChallenge (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.completedDayQuestsMask (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.completedQuestsCount (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.fullyCompletedDayQuestsMask (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.fullyCompletedQuestsCount (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.hasNewCompletedQuests (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.isChallengeCompleted (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.isInChallengeView (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.marathonQuests (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.quests (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.questsCount (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.tokens (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.clear (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.fini (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getActionEntities (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getActions (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getActiveQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getAffectedAction (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getAllEvents (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getAllQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getBattleQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getBoosterAction (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getCompensation (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getCurrentEvents (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getDailyQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getEconomicsAction (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getEvents (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getFutureEvents (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getGroups (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getHiddenQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getItemAction (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getMotiveQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getPersonalMissions (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getPremiumQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getProgressiveReward (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getQuestByID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getRankedQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getRentAction (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.init (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.start (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.stop (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.update (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_PROPERTY → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.dailyQuests (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_PROPERTY → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.isStarted (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_PROPERTY → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.prefetcher (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_PROPERTY → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.questsProgress (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — DECLARES_PROPERTY → holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.waitForSync (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.MessageData._asdict (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.MessageData._make (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.MessageData._replace (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_PROPERTY → holiday_ops.messenger.formatters.token_quest_subformatters.MessageData.data (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_PROPERTY → holiday_ops.messenger.formatters.token_quest_subformatters.MessageData.settings (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.MessageData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel — DECLARES_METHOD → holiday_ops.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- holiday_ops.messenger.formatters.token_quest_subformatters — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.messenger.formatters.token_quest_subformatters — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:22Z | runtime_introspection | Read-only REPL inventory: 191 symbols and 186 relationships.
