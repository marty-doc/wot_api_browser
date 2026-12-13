# customization_quests runtime API

- Module: customization_quests
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:08Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### customization_quests

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "C11N_QUESTS_PROGRESSION_SOURCE_PATH", 
    "CustomizationQuest", 
    "EVENT_TYPE", 
    "QuestValidationSerializer", 
    "_createCache", 
    "absolute_import", 
    "collectSections", 
    "customizationQuestsFromFile", 
    "g_cust_cache", 
    "init", 
    "itertools", 
    "namedtuple", 
    "pdc", 
    "readQuestsFromFile"
  ]
}

### customization_quests.CustomizationQuest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CustomizationQuest(questID, questName, questDescr, questClientData)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "questClientData", 
    "questDescr", 
    "questID", 
    "questName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### customization_quests.CustomizationQuest._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "customization_quests.CustomizationQuest"
}

### customization_quests.CustomizationQuest._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CustomizationQuest object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "customization_quests.CustomizationQuest"
}

### customization_quests.CustomizationQuest._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CustomizationQuest object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "customization_quests.CustomizationQuest"
}

### customization_quests.CustomizationQuest.questClientData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "customization_quests.CustomizationQuest"
}

### customization_quests.CustomizationQuest.questDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "customization_quests.CustomizationQuest"
}

### customization_quests.CustomizationQuest.questID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "customization_quests.CustomizationQuest"
}

### customization_quests.CustomizationQuest.questName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "customization_quests.CustomizationQuest"
}

### customization_quests.EVENT_TYPE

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

### customization_quests.QuestValidationSerializer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "deserialize"
  ], 
  "bases": [
    "persistent_data_cache_common.serializers.WGPickleSerializer"
  ]
}

### customization_quests.QuestValidationSerializer.deserialize

- Kind: method
- Signature: (self, serializedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "customization_quests.QuestValidationSerializer"
}

### customization_quests._createCache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### customization_quests.collectSections

- Kind: function
- Signature: (root)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### customization_quests.customizationQuestsFromFile

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### customization_quests.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### customization_quests.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### customization_quests.readQuestsFromFile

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

- customization_quests.CustomizationQuest — DECLARES_METHOD → customization_quests.CustomizationQuest._asdict (Runtime class dictionary)
- customization_quests.CustomizationQuest — DECLARES_METHOD → customization_quests.CustomizationQuest._make (Runtime class dictionary)
- customization_quests.CustomizationQuest — DECLARES_METHOD → customization_quests.CustomizationQuest._replace (Runtime class dictionary)
- customization_quests.CustomizationQuest — DECLARES_PROPERTY → customization_quests.CustomizationQuest.questClientData (Runtime property descriptor)
- customization_quests.CustomizationQuest — DECLARES_PROPERTY → customization_quests.CustomizationQuest.questDescr (Runtime property descriptor)
- customization_quests.CustomizationQuest — DECLARES_PROPERTY → customization_quests.CustomizationQuest.questID (Runtime property descriptor)
- customization_quests.CustomizationQuest — DECLARES_PROPERTY → customization_quests.CustomizationQuest.questName (Runtime property descriptor)
- customization_quests.CustomizationQuest — INHERITS → __builtin__.tuple (Runtime class __bases__)
- customization_quests.QuestValidationSerializer — DECLARES_METHOD → customization_quests.QuestValidationSerializer.deserialize (Runtime class dictionary)
- customization_quests.QuestValidationSerializer — INHERITS → persistent_data_cache_common.serializers.WGPickleSerializer (Runtime class __bases__)
- customization_quests — IMPORTS → itertools (Runtime module namespace reference)
- customization_quests — IMPORTS → persistent_data_cache_common (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:08Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 12 relationships.
