# static_quests runtime API

- Module: static_quests
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:51Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### static_quests

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "EVENT_TYPE", 
    "STATIC_QUEST_SOURCE_PATH", 
    "StaticQuest", 
    "_StaticQuestsCache", 
    "_createCache", 
    "_logger", 
    "absolute_import", 
    "collectSections", 
    "g_extensionsManager", 
    "g_staticCache", 
    "init", 
    "itertools", 
    "logging", 
    "namedtuple", 
    "pdc", 
    "readQuestsFromFile", 
    "typing"
  ]
}

### static_quests.EVENT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ACTION", 
    "BATTLE_QUEST", 
    "C11N_PROGRESSION", 
    "ELEN_QUEST", 
    "GROUP", 
    "HANGAR_QUEST", 
    "LAST", 
    "LIKE_BATTLE_QUESTS", 
    "LIKE_TOKEN_QUESTS", 
    "MISC_DATA_RANGE", 
    "MOTIVE_QUEST", 
    "NAME_TO_TYPE", 
    "NT_QUEST", 
    "ONE_BONUS_QUEST", 
    "PERSONAL_MISSION", 
    "PERSONAL_QUEST", 
    "POTAPOV_QUEST", 
    "QUESTS_WITH_SHOP_BUTTON", 
    "QUEST_RANGE", 
    "QUEST_USE_FOR_C11N_PROGRESS", 
    "QUEST_WITHOUT_DYNAMIC_UPDATE", 
    "QUEST_WITH_DYNAMIC_CLIENT_DATA", 
    "RANKED_QUEST", 
    "REF_SYSTEM_QUEST_DEPRECATED", 
    "SHARED_QUESTS", 
    "TOKEN_QUEST", 
    "TUTORIAL", 
    "TYPE_TO_NAME"
  ], 
  "bases": []
}

### static_quests.StaticQuest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

StaticQuest(questID, questData)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "questData", 
    "questID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### static_quests.StaticQuest._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "static_quests.StaticQuest", 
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

### static_quests.StaticQuest._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new StaticQuest object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "static_quests.StaticQuest", 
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

### static_quests.StaticQuest._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new StaticQuest object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "static_quests.StaticQuest", 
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

### static_quests.StaticQuest.questData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "static_quests.StaticQuest"
}

### static_quests.StaticQuest.questID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "static_quests.StaticQuest"
}

### static_quests._StaticQuestsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getAllQuests", 
    "getQuestByID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### static_quests._StaticQuestsCache.getAllQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "static_quests._StaticQuestsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/static_quests.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### static_quests._StaticQuestsCache.getQuestByID

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "static_quests._StaticQuestsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/static_quests.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### static_quests._createCache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/static_quests.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### static_quests._logger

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

### static_quests.collectSections

- Kind: function
- Signature: (root)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "root"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/quest_xml_source.py", 
    "first_line": 1331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### static_quests.g_staticCache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_StaticQuestsCache__quests", 
      "type": "__builtin__.list"
    }
  ], 
  "class": "static_quests._StaticQuestsCache"
}

### static_quests.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/static_quests.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### static_quests.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### static_quests.readQuestsFromFile

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "filePath", 
      "eventType", 
      "auxData"
    ], 
    "code_flags": 16483, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/quest_cache_helpers.py", 
    "first_line": 39, 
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

- static_quests.StaticQuest — DECLARES_METHOD → static_quests.StaticQuest._asdict (Runtime class dictionary)
- static_quests.StaticQuest — DECLARES_METHOD → static_quests.StaticQuest._make (Runtime class dictionary)
- static_quests.StaticQuest — DECLARES_METHOD → static_quests.StaticQuest._replace (Runtime class dictionary)
- static_quests.StaticQuest — DECLARES_PROPERTY → static_quests.StaticQuest.questData (Runtime property descriptor)
- static_quests.StaticQuest — DECLARES_PROPERTY → static_quests.StaticQuest.questID (Runtime property descriptor)
- static_quests.StaticQuest — INHERITS → __builtin__.tuple (Runtime class __bases__)
- static_quests._StaticQuestsCache — DECLARES_METHOD → static_quests._StaticQuestsCache.getAllQuests (Runtime class dictionary)
- static_quests._StaticQuestsCache — DECLARES_METHOD → static_quests._StaticQuestsCache.getQuestByID (Runtime class dictionary)
- static_quests._StaticQuestsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- static_quests — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- static_quests — EXPOSES_RUNTIME_INSTANCE → static_quests._StaticQuestsCache (Instance found in module global namespace)
- static_quests — IMPORTS → itertools (Runtime module namespace reference)
- static_quests — IMPORTS → logging (Runtime module namespace reference)
- static_quests — IMPORTS → persistent_data_cache_common (Runtime module namespace reference)
- static_quests — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:51Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 15 relationships.
