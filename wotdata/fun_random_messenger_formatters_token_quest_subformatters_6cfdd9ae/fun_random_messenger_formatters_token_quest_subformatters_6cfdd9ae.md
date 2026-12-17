# fun_random.messenger.formatters.token_quest_subformatters runtime API

- Module: fun_random.messenger.formatters.token_quest_subformatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:24Z
- Symbols: 86
- Resources: 0

## Runtime symbols

### fun_random.messenger.formatters.token_quest_subformatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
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
  "attribute_count": 0, 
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
  "attribute_count": 5, 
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
  "attribute_count": 9, 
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
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeAssetsPointer

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeDetailedUserName

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeIconsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeLocalsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeNameKwargs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getModeUserName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin.getPrebattleConditionIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter._formatModeItemsSingleQuest

- Kind: method
- Signature: (self, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunModeItemsQuestAsyncFormatter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsAsyncFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsAsyncFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsAsyncFormatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsAsyncFormatter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter._formatProgressionCompletion

- Kind: method
- Signature: (self, progression, rewardsFmt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "progression", 
      "rewardsFmt"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter._formatSingleQuestCompletion

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progressionWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter._getAchievesFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsBaseFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsSyncFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsSyncFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsSyncFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionRewardsSyncFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher.showActiveProgressionPage

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progressionWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher.startProgressionListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher.stopProgressionListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunProgressionWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter._sortTokenFunc

- Kind: method
- Signature: (cls, tokenId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokenId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "data", 
      "asBattleFormatter", 
      "processCustomizations", 
      "processTokens"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "fun_random/scripts/client/fun_random/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomLootBoxTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "attribute_count": 4, 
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
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/notification/decorators.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator._FunRandomProgressionStageMessageDecorator__updateProgression

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/notification/decorators.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/notification/decorators.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.FunRandomProgressionStageMessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/notification/decorators.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 5, 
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
  "attribute_count": 6, 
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
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.MessageData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.MessageData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.MessageData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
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
  "attribute_count": 6, 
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
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 15, 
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
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__extractPets

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve

- Kind: method
- Signature: (cls, key, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 147531, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4726, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._extractAchievements

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processDogTags

- Kind: method
- Signature: (cls, dogTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "dogTags"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processLootBoxToken

- Kind: method
- Signature: (cls, tokenID, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tokenID", 
      "count"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "data", 
      "asBattleFormatter", 
      "processCustomizations", 
      "processTokens"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "data", 
      "asBattleFormatter", 
      "processCustomizations", 
      "processTokens"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "data", 
      "key", 
      "priorityLevel", 
      "messageType", 
      "messageSubtype", 
      "decorator"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.canBeEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.format

- Kind: method
- Signature: (self, data, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 147527, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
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
  "attribute_count": 3, 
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
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dossierData", 
      "popUpRecords"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter.getPopUps

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter.getQuestOfThisGroup

- Kind: method
- Signature: (cls, questIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.getProgressionInfoByExecutor

- Kind: function
- Signature: (executorQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "executorQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_helpers.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.getRewardsForQuests

- Kind: function
- Signature: (message, questIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "message", 
      "questIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel_helpers.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.hasActiveProgression

- Kind: function
- Signature: (defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "defReturn", 
      "abortAction"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.viewkeys

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### fun_random.messenger.formatters.token_quest_subformatters.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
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

- 2026-12-17T12:03:24Z | runtime_introspection | Read-only REPL inventory: 86 symbols and 87 relationships.
