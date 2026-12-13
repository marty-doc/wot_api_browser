# holiday_ops.gui.impl.lobby.challenge.helper runtime API

- Module: holiday_ops.gui.impl.lobby.challenge.helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:59Z
- Symbols: 75
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.challenge.helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "CelebrityQuestTokenParts", 
    "HoChallengeCondFormatter", 
    "HoChallengeQuestParams", 
    "IItemsCache", 
    "MASTERY_CHALLENGE_DISCOUNT_TOKEN", 
    "MASTERY_CHALLENGE_REWARD_RECEIVED_TOKEN", 
    "MASTERY_CHALLENGE_REWARD_TOKEN", 
    "MISSIONS_ALIASES", 
    "MasteryProgressionRewardLevelModel", 
    "MissionBonusAndPostBattleCondFormatter", 
    "OVERLAY_BONUS_NAMES", 
    "PETS", 
    "RewardState", 
    "STYLE_3D", 
    "VEHICLES", 
    "Win", 
    "_getHasOverlay", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "fillMasteryProgression", 
    "findFirst", 
    "first", 
    "getAdvancedBonusName", 
    "getCelebrityMasteryQuests", 
    "getChallengeBonusPacker", 
    "getFullSealTokensCount", 
    "getLastMasteryQuest", 
    "getMasteryBonus", 
    "getMasteryDiscountPercent", 
    "getMasteryProgressionBonusPacker", 
    "getMasteryProgressionRewardState", 
    "getSortedMasteryQuestsIDs", 
    "logging", 
    "masteryProgressionTokenCountExtractor", 
    "packBonusModelAndTooltipData", 
    "packHoChallengeBonuses", 
    "parseHoChallengeQuestsParams", 
    "reprSlots", 
    "typing"
  ]
}

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts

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

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.getFullQuestIDSortKey

- Kind: method
- Signature: (cls, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.getFullQuestInfo

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.getFullQuestOrderInfo

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.getTypeFromFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.isBattleQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.isCelebrityFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.isDayQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.isRerollQuestsID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.isRewardQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeQuestID

- Kind: method
- Signature: (cls, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeQuestIDFromDigits

- Kind: method
- Signature: (cls, typeNum, questNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeQuestRerollToken

- Kind: method
- Signature: (cls, questInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID

- Kind: method
- Signature: (cls, questID, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

### holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getFormattedField", 
    "_packCondition", 
    "_packConditions", 
    "_packSeparator"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.MissionBonusAndPostBattleCondFormatter"
  ]
}

### holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter._getFormattedField

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter"
}

### holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter._packCondition

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter"
}

### holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter._packConditions

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter"
}

### holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter._packSeparator

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter"
}

### holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeQuestParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "condCurrent", 
    "condTotal", 
    "iconKey", 
    "isCumulative", 
    "levelCondition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache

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

### holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache"
}

### holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache"
}

### holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache"
}

### holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache"
}

### holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache"
}

### holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache"
}

### holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache"
}

### holiday_ops.gui.impl.lobby.challenge.helper.MASTERY_CHALLENGE_DISCOUNT_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.impl.lobby.challenge.helper.MASTERY_CHALLENGE_REWARD_RECEIVED_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.impl.lobby.challenge.helper.MASTERY_CHALLENGE_REWARD_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.impl.lobby.challenge.helper.MISSIONS_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ACHIEVEMENT_RENDERER", 
    "ALTERNATIVE_CONDITIONS_SEPARATOR", 
    "ANG_GROUP_BIG_LINKAGE", 
    "ANG_GROUP_DETAILED_LINKAGE", 
    "ANG_GROUP_LINKAGE", 
    "BATTLE_CONDITION", 
    "BATTLE_CONDITION_SMALL", 
    "CUMULATIVE", 
    "GROUPBY_LEVEL_RENDERER", 
    "GROUPBY_NATION_RENDERER", 
    "GROUPBY_VEHICLE_RENDERER", 
    "GROUPBY_VEH_TYPE_RENDERER", 
    "MINIMIZED_BATTLE_CONDITION", 
    "MINIMIZED_TOKEN_CONDITION", 
    "MISSION_RENDERER_WIDTH_LARGE", 
    "MISSION_RENDERER_WIDTH_SMALL", 
    "MISSION_RENDERER_WIDTH_SWITCH", 
    "NONE", 
    "OR_CONDITIONS_SEPARATOR", 
    "TOKENS_GROUP_BIG_LINKAGE", 
    "TOKEN_CONDITION", 
    "VEHICLE_ITEM_RENDERER", 
    "VEHICLE_TYPE_RENDERER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getProgress", 
    "getRewards", 
    "getRewardsType", 
    "setProgress", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel"
}

### holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel.getProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel"
}

### holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel"
}

### holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel"
}

### holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel.setProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel"
}

### holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel"
}

### holiday_ops.gui.impl.lobby.challenge.helper.MissionBonusAndPostBattleCondFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_packSeparator", 
    "format"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionsFormatter"
  ]
}

### holiday_ops.gui.impl.lobby.challenge.helper.MissionBonusAndPostBattleCondFormatter._packSeparator

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.MissionBonusAndPostBattleCondFormatter"
}

### holiday_ops.gui.impl.lobby.challenge.helper.MissionBonusAndPostBattleCondFormatter.format

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.MissionBonusAndPostBattleCondFormatter"
}

### holiday_ops.gui.impl.lobby.challenge.helper.PETS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.impl.lobby.challenge.helper.RewardState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "AVAILABLE", 
    "OBTAINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.gui.impl.lobby.challenge.helper.STYLE_3D

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.impl.lobby.challenge.helper.VEHICLES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.impl.lobby.challenge.helper.Win

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getValue", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable"
  ]
}

### holiday_ops.gui.impl.lobby.challenge.helper.Win.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.Win"
}

### holiday_ops.gui.impl.lobby.challenge.helper.Win.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.Win"
}

### holiday_ops.gui.impl.lobby.challenge.helper._getHasOverlay

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.challenge.helper._logger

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

### holiday_ops.gui.impl.lobby.challenge.helper.fillMasteryProgression

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.challenge.helper.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.challenge.helper.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.challenge.helper.getAdvancedBonusName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.challenge.helper.getCelebrityMasteryQuests

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.challenge.helper.getChallengeBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.challenge.helper.getFullSealTokensCount

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.challenge.helper.getLastMasteryQuest

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.challenge.helper.getMasteryBonus

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.challenge.helper.getMasteryDiscountPercent

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.challenge.helper.getMasteryProgressionBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.challenge.helper.getMasteryProgressionRewardState

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.challenge.helper.getSortedMasteryQuestsIDs

- Kind: function
- Signature: (quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.challenge.helper.masteryProgressionTokenCountExtractor

- Kind: function
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.challenge.helper.packBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.challenge.helper.packHoChallengeBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.challenge.helper.parseHoChallengeQuestsParams

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.challenge.helper.reprSlots

- Kind: function
- Signature: (self)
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

- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.getFullQuestIDSortKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.getFullQuestInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.getFullQuestOrderInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.getTypeFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.isBattleQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.isCelebrityFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.isDayQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.isRerollQuestsID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.isRewardQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeQuestIDFromDigits (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeQuestRerollToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter._getFormattedField (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter._packCondition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter._packConditions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter._packSeparator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter — INHERITS → gui.Scaleform.daapi.view.lobby.missions.cards_formatters.MissionBonusAndPostBattleCondFormatter (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeQuestParams — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.challenge.helper.MISSIONS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel.getProgress (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel.getRewards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel.getRewardsType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel.setProgress (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel.setRewards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.challenge.helper.MissionBonusAndPostBattleCondFormatter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.MissionBonusAndPostBattleCondFormatter._packSeparator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.MissionBonusAndPostBattleCondFormatter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.MissionBonusAndPostBattleCondFormatter.format (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.MissionBonusAndPostBattleCondFormatter — INHERITS → gui.server_events.cond_formatters.formatters.ConditionsFormatter (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.challenge.helper.RewardState — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.challenge.helper.Win — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.Win.getValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.Win — DECLARES_METHOD → holiday_ops.gui.impl.lobby.challenge.helper.Win.negate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.Win — INHERITS → gui.server_events.conditions._Condition (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.challenge.helper.Win — INHERITS → gui.server_events.conditions._Negatable (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.challenge.helper — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.gui.impl.lobby.challenge.helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.challenge.helper — IMPORTS → logging (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.challenge.helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:59Z | runtime_introspection | Read-only REPL inventory: 75 symbols and 53 relationships.
