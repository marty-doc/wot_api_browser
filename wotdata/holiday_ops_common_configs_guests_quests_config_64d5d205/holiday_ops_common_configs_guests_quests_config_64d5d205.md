# holiday_ops_common.configs.guests_quests_config runtime API

- Module: holiday_ops_common.configs.guests_quests_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:01Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### holiday_ops_common.configs.guests_quests_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "Callable", 
    "Dict", 
    "GuestQuest", 
    "GuestQuests", 
    "GuestsQuestsConfig", 
    "GuestsQuestsConsts", 
    "List", 
    "Optional", 
    "absolute_import", 
    "lmap", 
    "viewitems"
  ]
}

### holiday_ops_common.configs.guests_quests_config.Callable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.guests_quests_config.Dict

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

### holiday_ops_common.configs.guests_quests_config.GuestQuest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_quest", 
    "getQuestDependencies", 
    "getQuestID", 
    "getQuestPrice", 
    "getQuestRewards", 
    "getQuestTokensRewards", 
    "getRawQuest", 
    "isQuestAvailable"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.guests_quests_config.GuestQuest.getQuestDependencies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.guests_quests_config.GuestQuest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/guests_quests_config.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.guests_quests_config.GuestQuest.getQuestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.guests_quests_config.GuestQuest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/guests_quests_config.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.guests_quests_config.GuestQuest.getQuestPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.guests_quests_config.GuestQuest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/guests_quests_config.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.guests_quests_config.GuestQuest.getQuestRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.guests_quests_config.GuestQuest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/guests_quests_config.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.guests_quests_config.GuestQuest.getQuestTokensRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.guests_quests_config.GuestQuest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checker"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/guests_quests_config.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.guests_quests_config.GuestQuest.getRawQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.guests_quests_config.GuestQuest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/guests_quests_config.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.guests_quests_config.GuestQuest.isQuestAvailable

- Kind: method
- Signature: (self, dependenciesChecker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.guests_quests_config.GuestQuest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dependenciesChecker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/guests_quests_config.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.guests_quests_config.GuestQuests

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_quests", 
    "getQuestByQuestID", 
    "getQuestByQuestIndex", 
    "getQuests"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.guests_quests_config.GuestQuests.getQuestByQuestID

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.guests_quests_config.GuestQuests", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/guests_quests_config.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.guests_quests_config.GuestQuests.getQuestByQuestIndex

- Kind: method
- Signature: (self, questIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.guests_quests_config.GuestQuests", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/guests_quests_config.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.guests_quests_config.GuestQuests.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.guests_quests_config.GuestQuests", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/guests_quests_config.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.guests_quests_config.GuestsQuestsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_config", 
    "getCompletedQuestsByGuest", 
    "getQuestsByGuest"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.guests_quests_config.GuestsQuestsConfig.getCompletedQuestsByGuest

- Kind: method
- Signature: (self, guestName, lastCompletedQuestIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.guests_quests_config.GuestsQuestsConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "guestName", 
      "lastCompletedQuestIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/guests_quests_config.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.guests_quests_config.GuestsQuestsConfig.getQuestsByGuest

- Kind: method
- Signature: (self, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.guests_quests_config.GuestsQuestsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guestName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/guests_quests_config.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.guests_quests_config.GuestsQuestsConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CONFIG_NAME", 
    "GUESTS", 
    "QUEST", 
    "QUEST_BONUS", 
    "QUEST_DEPENDENCIES", 
    "QUEST_ID", 
    "QUEST_PRICE", 
    "QUEST_REWARDS", 
    "TOKEN", 
    "TOKENS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.guests_quests_config.List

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

### holiday_ops_common.configs.guests_quests_config.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "map(function, sequence[, sequence, ...]) -> list\n\nReturn a list of the results of applying the function to the items of\nthe argument sequence(s).  If more than one sequence is given, the\nfunction is called with an argument list consisting of the corresponding\nitem of each sequence, substituting None for missing values when not all\nsequences have the same length.  If the function is None, return a list of\nthe items of the sequence (or a list of tuples if more than one sequence).", 
    "kind": "native_callable"
  }
}

### holiday_ops_common.configs.guests_quests_config.viewitems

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
    "first_line": 272, 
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

- holiday_ops_common.configs.guests_quests_config.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.guests_quests_config.Callable — INHERITS → _abcoll.Callable (Runtime class __bases__)
- holiday_ops_common.configs.guests_quests_config.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- holiday_ops_common.configs.guests_quests_config.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- holiday_ops_common.configs.guests_quests_config.GuestQuests — DECLARES_METHOD → holiday_ops_common.configs.guests_quests_config.GuestQuests.getQuestByQuestID (Runtime class dictionary)
- holiday_ops_common.configs.guests_quests_config.GuestQuests — DECLARES_METHOD → holiday_ops_common.configs.guests_quests_config.GuestQuests.getQuestByQuestIndex (Runtime class dictionary)
- holiday_ops_common.configs.guests_quests_config.GuestQuests — DECLARES_METHOD → holiday_ops_common.configs.guests_quests_config.GuestQuests.getQuests (Runtime class dictionary)
- holiday_ops_common.configs.guests_quests_config.GuestQuests — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.guests_quests_config.GuestQuest — DECLARES_METHOD → holiday_ops_common.configs.guests_quests_config.GuestQuest.getQuestDependencies (Runtime class dictionary)
- holiday_ops_common.configs.guests_quests_config.GuestQuest — DECLARES_METHOD → holiday_ops_common.configs.guests_quests_config.GuestQuest.getQuestID (Runtime class dictionary)
- holiday_ops_common.configs.guests_quests_config.GuestQuest — DECLARES_METHOD → holiday_ops_common.configs.guests_quests_config.GuestQuest.getQuestPrice (Runtime class dictionary)
- holiday_ops_common.configs.guests_quests_config.GuestQuest — DECLARES_METHOD → holiday_ops_common.configs.guests_quests_config.GuestQuest.getQuestRewards (Runtime class dictionary)
- holiday_ops_common.configs.guests_quests_config.GuestQuest — DECLARES_METHOD → holiday_ops_common.configs.guests_quests_config.GuestQuest.getQuestTokensRewards (Runtime class dictionary)
- holiday_ops_common.configs.guests_quests_config.GuestQuest — DECLARES_METHOD → holiday_ops_common.configs.guests_quests_config.GuestQuest.getRawQuest (Runtime class dictionary)
- holiday_ops_common.configs.guests_quests_config.GuestQuest — DECLARES_METHOD → holiday_ops_common.configs.guests_quests_config.GuestQuest.isQuestAvailable (Runtime class dictionary)
- holiday_ops_common.configs.guests_quests_config.GuestQuest — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.guests_quests_config.GuestsQuestsConfig — DECLARES_METHOD → holiday_ops_common.configs.guests_quests_config.GuestsQuestsConfig.getCompletedQuestsByGuest (Runtime class dictionary)
- holiday_ops_common.configs.guests_quests_config.GuestsQuestsConfig — DECLARES_METHOD → holiday_ops_common.configs.guests_quests_config.GuestsQuestsConfig.getQuestsByGuest (Runtime class dictionary)
- holiday_ops_common.configs.guests_quests_config.GuestsQuestsConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.guests_quests_config.GuestsQuestsConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.guests_quests_config.List — INHERITS → __builtin__.list (Runtime class __bases__)
- holiday_ops_common.configs.guests_quests_config.List — INHERITS → typing.MutableSequence (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:01Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 22 relationships.
