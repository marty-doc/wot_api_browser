# fun_random.messenger.formatters.token_quest_subformatters runtime API

- Module: fun_random.messenger.formatters.token_quest_subformatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:16Z
- Symbols: 86
- Resources: 0

## Runtime symbols

### fun_random.messenger.formatters.token_quest_subformatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "AsyncTokenQuestsSubFormatter", 
    "Dict", 
    "FEP_CATEGORY", 
    "FEP_MODE_ITEMS_QUEST_ID", 
    "FEP_PROGRESSION_EXECUTOR_QUEST_ID", 
    "FunAssetPacksMixin", 
    "FunModeItemsQuestAsyncFormatter", 
    "FunProgressionRewardsAsyncFormatter", 
    "FunProgressionRewardsBaseFormatter", 
    "FunProgressionRewardsSyncFormatter", 
    "FunProgressionWatcher", 
    "FunRandomLootBoxFormatter", 
    "FunRandomLootBoxTypes", 
    "FunRandomProgressionStageMessageDecorator", 
    "LOOTBOX_TOKEN_PREFIX", 
    "List", 
    "MessageData", 
    "NotificationPriorityLevel", 
    "ONE_DAY", 
    "QuestAchievesFormatter", 
    "R", 
    "ServiceChannelFormatter", 
    "SyncTokenQuestsSubFormatter", 
    "TokenQuestsSubFormatter", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "g_settings", 
    "getProgressionInfoByExecutor", 
    "getRewardsForQuests", 
    "hasActiveProgression", 
    "text_styles", 
    "viewkeys", 
    "viewvalues"
  ]
}

### fun_random.messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter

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

### fun_random.messenger.formatters.token_quest_subformatters.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### fun_random.messenger.formatters.token_quest_subformatters.FEP_CATEGORY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.messenger.formatters.token_quest_subformatters.FEP_MODE_ITEMS_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.messenger.formatters.token_quest_subformatters.FEP_PROGRESSION_EXECUTOR_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeAssetsConfiguration

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeAssetsPointer

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeDetailedUserName

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeIconsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeLocalsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeNameKwargs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeUserName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getPrebattleConditionIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_FunModeItemsQuestAsyncFormatter__INFO_TEMPLATE", 
    "_format", 
    "_formatModeItemsSingleQuest", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
  ]
}

### fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter._format

- Kind: method
- Signature: (self, message, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter._formatModeItemsSingleQuest

- Kind: method
- Signature: (self, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsAsyncFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getAchievesFormatter", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter", 
    "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter"
  ]
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsAsyncFormatter._getAchievesFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsAsyncFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsAsyncFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsAsyncFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_FunProgressionRewardsBaseFormatter__INFO_TEMPLATE", 
    "_FunProgressionRewardsBaseFormatter__PROGRESSION_STAGE_TEMPLATE", 
    "_FunProgressionRewardsBaseFormatter__RES_SHORTCUT", 
    "_format", 
    "_formatProgressionCompletion", 
    "_formatSingleQuestCompletion", 
    "_getAchievesFormatter", 
    "_isQuestOfThisGroup"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter._format

- Kind: method
- Signature: (self, message, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter._formatProgressionCompletion

- Kind: method
- Signature: (self, progression, rewardsFmt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter._formatSingleQuestCompletion

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter._getAchievesFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsSyncFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getAchievesFormatter", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter", 
    "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter"
  ]
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsSyncFormatter._getAchievesFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsSyncFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsSyncFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsSyncFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getActiveProgression", 
    "showActiveProgressionPage", 
    "startProgressionListening", 
    "stopProgressionListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher.getActiveProgression

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher.showActiveProgressionPage

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher.startProgressionListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher.stopProgressionListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_processTokens", 
    "_sortTokenFunc", 
    "getFormattedAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
  ]
}

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter._sortTokenFunc

- Kind: method
- Signature: (cls, tokenId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "EPIC", 
    "LEGENDARY", 
    "ORDERED", 
    "ORDINARY", 
    "RARE", 
    "UNUSUAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_FunRandomProgressionStageMessageDecorator__updateButtons", 
    "_FunRandomProgressionStageMessageDecorator__updateProgression", 
    "_make", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator._FunRandomProgressionStageMessageDecorator__updateButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator._FunRandomProgressionStageMessageDecorator__updateProgression

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator"
}

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator"
}

### fun_random.messenger.formatters.token_quest_subformatters.LOOTBOX_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### fun_random.messenger.formatters.token_quest_subformatters.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### fun_random.messenger.formatters.token_quest_subformatters.MessageData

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

### fun_random.messenger.formatters.token_quest_subformatters.MessageData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.MessageData"
}

### fun_random.messenger.formatters.token_quest_subformatters.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.MessageData"
}

### fun_random.messenger.formatters.token_quest_subformatters.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.MessageData"
}

### fun_random.messenger.formatters.token_quest_subformatters.MessageData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.MessageData"
}

### fun_random.messenger.formatters.token_quest_subformatters.MessageData.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.MessageData"
}

### fun_random.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel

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

### fun_random.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel"
}

### fun_random.messenger.formatters.token_quest_subformatters.ONE_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter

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

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractPets

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve

- Kind: method
- Signature: (cls, key, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._extractAchievements

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processDogTags

- Kind: method
- Signature: (cls, dogTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processLootBoxToken

- Kind: method
- Signature: (cls, tokenID, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter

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

### fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter._getGuiSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.canBeEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.format

- Kind: method
- Signature: (self, data, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

### fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDossierPopUps", 
    "getPopUps", 
    "getQuestOfThisGroup"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter"
  ]
}

### fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter._getDossierPopUps

- Kind: method
- Signature: (self, dossierData, popUpRecords)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter.getPopUps

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter.getQuestOfThisGroup

- Kind: method
- Signature: (cls, questIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
}

### fun_random.messenger.formatters.token_quest_subformatters.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.messenger.formatters.token_quest_subformatters.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.messenger.formatters.token_quest_subformatters.getProgressionInfoByExecutor

- Kind: function
- Signature: (executorQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.messenger.formatters.token_quest_subformatters.getRewardsForQuests

- Kind: function
- Signature: (message, questIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.messenger.formatters.token_quest_subformatters.hasActiveProgression

- Kind: function
- Signature: (defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.messenger.formatters.token_quest_subformatters.viewkeys

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.messenger.formatters.token_quest_subformatters.viewvalues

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

- fun_random.messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter — INHERITS → messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter — INHERITS → messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter._format (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter._formatModeItemsSingleQuest (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter._isQuestOfThisGroup (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter.format (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter — INHERITS → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter — INHERITS → messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsAsyncFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsAsyncFormatter._getAchievesFormatter (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsAsyncFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsAsyncFormatter.format (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsAsyncFormatter — INHERITS → fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsAsyncFormatter — INHERITS → messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter._format (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter._formatProgressionCompletion (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter._formatSingleQuestCompletion (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter._getAchievesFormatter (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter._isQuestOfThisGroup (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter — INHERITS → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter — INHERITS → fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter — INHERITS → messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsSyncFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsSyncFormatter._getAchievesFormatter (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsSyncFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsSyncFormatter.format (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsSyncFormatter — INHERITS → fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsSyncFormatter — INHERITS → messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher.getActiveProgression (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher.showActiveProgressionPage (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher.startProgressionListening (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher.stopProgressionListening (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter._processTokens (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter._sortTokenFunc (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter.getFormattedAchieves (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter — INHERITS → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter — INHERITS → messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator._FunRandomProgressionStageMessageDecorator__updateButtons (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator._FunRandomProgressionStageMessageDecorator__updateProgression (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator._make (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator.clear (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator — INHERITS → fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.List — INHERITS → __builtin__.list (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.MessageData._asdict (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.MessageData._make (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.MessageData._replace (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_PROPERTY → fun_random.messenger.formatters.token_quest_subformatters.MessageData.data (Runtime property descriptor)
- fun_random.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_PROPERTY → fun_random.messenger.formatters.token_quest_subformatters.MessageData.settings (Runtime property descriptor)
- fun_random.messenger.formatters.token_quest_subformatters.MessageData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractPets (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._extractAchievements (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processDogTags (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processLootBoxToken (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processTokens (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.format (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter — INHERITS → messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter._getDossierPopUps (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter.getPopUps (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter — DECLARES_METHOD → fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter.getQuestOfThisGroup (Runtime class dictionary)
- fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter — INHERITS → messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.token_quest_subformatters — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- fun_random.messenger.formatters.token_quest_subformatters — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:33Z | runtime_introspection | Read-only REPL inventory: 86 symbols and 87 relationships.
