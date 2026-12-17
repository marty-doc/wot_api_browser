# grinch.messenger.formatters.token_quest_subformatters runtime API

- Module: grinch.messenger.formatters.token_quest_subformatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:48Z
- Symbols: 55
- Resources: 0

## Runtime symbols

### grinch.messenger.formatters.token_quest_subformatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "GrinchProgressionRewardsBaseFormatter", 
    "GrinchProgressionRewardsSyncFormatter", 
    "IGrinchProgressionController", 
    "MessageData", 
    "NotificationPriorityLevel", 
    "PREFIX", 
    "ServiceChannelFormatter", 
    "SyncTokenQuestsSubFormatter", 
    "TokenQuestsSubFormatter", 
    "absolute_import", 
    "dependency", 
    "g_settings", 
    "getRewardsForQuests"
  ]
}

### grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_GrinchProgressionRewardsBaseFormatter__gpController", 
    "_format", 
    "_formatSingleQuestCompletion", 
    "_isQuestOfThisGroup"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

### grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter._format

- Kind: method
- Signature: (self, message, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter._formatSingleQuestCompletion

- Kind: method
- Signature: (self, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter._isQuestOfThisGroup

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsSyncFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter", 
    "grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter"
  ]
}

### grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsSyncFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsSyncFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/messenger/formatters/token_quest_subformatters.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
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

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.enoughForClaimReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getChapterDates

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getClaimableRewardsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getCurrentChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getCurrentSeasonChapters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getEndEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getFinalStepPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getGrinchVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getIsFirstEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getMaxChapterStep

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getNextChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getPointsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getPreviousPointsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getProgressionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getStartEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getTimeTillSeasonStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getUserProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.isStepClaimed

- Kind: method
- Signature: (self, chapterId, stepId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterId", 
      "stepId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.setClaimableRewardsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.setIsFirstEntry

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.setPointsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.setPreviousPointsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

### grinch.messenger.formatters.token_quest_subformatters.MessageData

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

### grinch.messenger.formatters.token_quest_subformatters.MessageData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.MessageData", 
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

### grinch.messenger.formatters.token_quest_subformatters.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.MessageData", 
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

### grinch.messenger.formatters.token_quest_subformatters.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.MessageData", 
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

### grinch.messenger.formatters.token_quest_subformatters.MessageData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.MessageData"
}

### grinch.messenger.formatters.token_quest_subformatters.MessageData.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.MessageData"
}

### grinch.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel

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

### grinch.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel", 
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

### grinch.messenger.formatters.token_quest_subformatters.PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter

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

### grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter._getGuiSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter", 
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

### grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.canBeEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter", 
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

### grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.format

- Kind: method
- Signature: (self, data, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter", 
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

### grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter", 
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

### grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter", 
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

### grinch.messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter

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

### grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter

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

### grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter._getDossierPopUps

- Kind: method
- Signature: (self, dossierData, popUpRecords)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter", 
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

### grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter.getPopUps

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter", 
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

### grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter.getQuestOfThisGroup

- Kind: method
- Signature: (cls, questIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter", 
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

### grinch.messenger.formatters.token_quest_subformatters.getRewardsForQuests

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter._format (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter._formatSingleQuestCompletion (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter._isQuestOfThisGroup (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter — INHERITS → messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsSyncFormatter — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsSyncFormatter.format (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsSyncFormatter — INHERITS → grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter (Runtime class __bases__)
- grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsSyncFormatter — INHERITS → messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter (Runtime class __bases__)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — DECLARES_PROPERTY → grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — DECLARES_PROPERTY → grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — DECLARES_PROPERTY → grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.token (Runtime property descriptor)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.MessageData._asdict (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.MessageData._make (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.MessageData._replace (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_PROPERTY → grinch.messenger.formatters.token_quest_subformatters.MessageData.data (Runtime property descriptor)
- grinch.messenger.formatters.token_quest_subformatters.MessageData — DECLARES_PROPERTY → grinch.messenger.formatters.token_quest_subformatters.MessageData.settings (Runtime property descriptor)
- grinch.messenger.formatters.token_quest_subformatters.MessageData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- grinch.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.format (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- grinch.messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter — INHERITS → messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter._getDossierPopUps (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter.getPopUps (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter — DECLARES_METHOD → grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter.getQuestOfThisGroup (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter — INHERITS → messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter (Runtime class __bases__)
- grinch.messenger.formatters.token_quest_subformatters — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:48Z | runtime_introspection | Read-only REPL inventory: 55 symbols and 56 relationships.
