# motivation_quests runtime API

- Module: motivation_quests
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:39Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### motivation_quests

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "EVENT_TYPE", 
    "ITEM_DEFS_PATH", 
    "LOG_WARNING", 
    "MotivationQuest", 
    "_QUESTS_DIR", 
    "_QUESTS_FILE", 
    "_QuestsCache", 
    "absolute_import", 
    "g_cache", 
    "init", 
    "makeI18nString", 
    "motivationQuestsFromFile", 
    "os", 
    "pformat", 
    "readQuestsFromFile"
  ]
}

### motivation_quests.EVENT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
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

### motivation_quests.ITEM_DEFS_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### motivation_quests.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### motivation_quests.MotivationQuest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "advice", 
    "congratulation", 
    "questData", 
    "questDescr", 
    "questID", 
    "questName", 
    "requirements"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### motivation_quests._QUESTS_DIR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### motivation_quests._QUESTS_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### motivation_quests._QuestsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getAllQuests", 
    "getQuestByID", 
    "getQuestIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### motivation_quests._QuestsCache.getAllQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "motivation_quests._QuestsCache"
}

### motivation_quests._QuestsCache.getQuestByID

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "motivation_quests._QuestsCache"
}

### motivation_quests._QuestsCache.getQuestIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "motivation_quests._QuestsCache"
}

### motivation_quests.g_cache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_QuestsCache__quests", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "motivation_quests._QuestsCache"
}

### motivation_quests.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### motivation_quests.makeI18nString

- Kind: function
- Signature: (string)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### motivation_quests.motivationQuestsFromFile

- Kind: function
- Signature: (pathToFile)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### motivation_quests.pformat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### motivation_quests.readQuestsFromFile

- Kind: function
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

- motivation_quests.MotivationQuest — INHERITS → __builtin__.object (Runtime class __bases__)
- motivation_quests._QuestsCache — DECLARES_METHOD → motivation_quests._QuestsCache.getAllQuests (Runtime class dictionary)
- motivation_quests._QuestsCache — DECLARES_METHOD → motivation_quests._QuestsCache.getQuestByID (Runtime class dictionary)
- motivation_quests._QuestsCache — DECLARES_METHOD → motivation_quests._QuestsCache.getQuestIDs (Runtime class dictionary)
- motivation_quests._QuestsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- motivation_quests — EXPOSES_RUNTIME_INSTANCE → motivation_quests._QuestsCache (Instance found in module global namespace)
- motivation_quests — IMPORTS → os (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:39Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 7 relationships.
