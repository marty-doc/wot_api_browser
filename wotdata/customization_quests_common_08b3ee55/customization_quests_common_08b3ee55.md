# customization_quests_common runtime API

- Module: customization_quests_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:08Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### customization_quests_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "CustQuestsCache", 
    "CustomizationType", 
    "Dict", 
    "EVENT_TYPE", 
    "Optional", 
    "PREFIX", 
    "SEPARATOR", 
    "TEMPLATE", 
    "absolute_import", 
    "deepcopy", 
    "deserializeToken", 
    "qpc", 
    "serializeToken", 
    "validateCustomizationQuestToken", 
    "validateToken", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

### customization_quests_common.CustQuestsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_groupByToken", 
    "addQuest", 
    "asDict", 
    "copy", 
    "setFinishTime", 
    "updateQuests"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### customization_quests_common.CustQuestsCache.addQuest

- Kind: method
- Signature: (self, et, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "customization_quests_common.CustQuestsCache"
}

### customization_quests_common.CustQuestsCache.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "customization_quests_common.CustQuestsCache"
}

### customization_quests_common.CustQuestsCache.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "customization_quests_common.CustQuestsCache"
}

### customization_quests_common.CustQuestsCache.setFinishTime

- Kind: method
- Signature: (self, tokenId, level, finishTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "customization_quests_common.CustQuestsCache"
}

### customization_quests_common.CustQuestsCache.updateQuests

- Kind: method
- Signature: (self, custQuestCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "customization_quests_common.CustQuestsCache"
}

### customization_quests_common.CustomizationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "COMMON_TYPES", 
    "DECAL", 
    "DISMOUNT_TYPE", 
    "FONT", 
    "FULL_RANGE", 
    "INSIGNIA", 
    "ITEM_GROUP", 
    "MODIFICATION", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RANGE", 
    "SEQUENCE", 
    "SIMPLE_OUTFIT_COMPONENT_TYPES", 
    "SIMPLE_TYPES", 
    "STAT_TRACKER", 
    "STYLE", 
    "STYLE_ONLY_RANGE", 
    "TYPES_FOR_EDITABLE_STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### customization_quests_common.Dict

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

### customization_quests_common.EVENT_TYPE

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

### customization_quests_common.PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### customization_quests_common.SEPARATOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### customization_quests_common.TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### customization_quests_common.deepcopy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### customization_quests_common.deserializeToken

- Kind: function
- Signature: (token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### customization_quests_common.qpc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_groupTokens", 
    "getFinishTimes", 
    "getGroupTokens", 
    "getItemsForGroup", 
    "getLevel", 
    "getTotalCount", 
    "getUnlockedCount", 
    "getUnlocks", 
    "isEverythingUnlocked", 
    "isGroupConcurrent", 
    "isGroupKnown", 
    "iterateItems", 
    "styleId"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### customization_quests_common.qpc.getFinishTimes

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "customization_quests_common.qpc"
}

### customization_quests_common.qpc.getGroupTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "customization_quests_common.qpc"
}

### customization_quests_common.qpc.getItemsForGroup

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "customization_quests_common.qpc"
}

### customization_quests_common.qpc.getLevel

- Kind: method
- Signature: (self, token, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "customization_quests_common.qpc"
}

### customization_quests_common.qpc.getTotalCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "customization_quests_common.qpc"
}

### customization_quests_common.qpc.getUnlockedCount

- Kind: method
- Signature: (self, token, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "customization_quests_common.qpc"
}

### customization_quests_common.qpc.getUnlocks

- Kind: method
- Signature: (self, token, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "customization_quests_common.qpc"
}

### customization_quests_common.qpc.isEverythingUnlocked

- Kind: method
- Signature: (self, token, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "customization_quests_common.qpc"
}

### customization_quests_common.qpc.isGroupConcurrent

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "customization_quests_common.qpc"
}

### customization_quests_common.qpc.isGroupKnown

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "customization_quests_common.qpc"
}

### customization_quests_common.qpc.iterateItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "customization_quests_common.qpc"
}

### customization_quests_common.serializeToken

- Kind: function
- Signature: (styleId, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### customization_quests_common.validateCustomizationQuestToken

- Kind: function
- Signature: (id, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### customization_quests_common.validateToken

- Kind: function
- Signature: (token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### customization_quests_common.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### customization_quests_common.viewvalues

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

- customization_quests_common.CustQuestsCache — DECLARES_METHOD → customization_quests_common.CustQuestsCache.addQuest (Runtime class dictionary)
- customization_quests_common.CustQuestsCache — DECLARES_METHOD → customization_quests_common.CustQuestsCache.asDict (Runtime class dictionary)
- customization_quests_common.CustQuestsCache — DECLARES_METHOD → customization_quests_common.CustQuestsCache.copy (Runtime class dictionary)
- customization_quests_common.CustQuestsCache — DECLARES_METHOD → customization_quests_common.CustQuestsCache.setFinishTime (Runtime class dictionary)
- customization_quests_common.CustQuestsCache — DECLARES_METHOD → customization_quests_common.CustQuestsCache.updateQuests (Runtime class dictionary)
- customization_quests_common.CustQuestsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- customization_quests_common.CustomizationType — INHERITS → __builtin__.object (Runtime class __bases__)
- customization_quests_common.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- customization_quests_common.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- customization_quests_common.qpc — DECLARES_METHOD → customization_quests_common.qpc.getFinishTimes (Runtime class dictionary)
- customization_quests_common.qpc — DECLARES_METHOD → customization_quests_common.qpc.getGroupTokens (Runtime class dictionary)
- customization_quests_common.qpc — DECLARES_METHOD → customization_quests_common.qpc.getItemsForGroup (Runtime class dictionary)
- customization_quests_common.qpc — DECLARES_METHOD → customization_quests_common.qpc.getLevel (Runtime class dictionary)
- customization_quests_common.qpc — DECLARES_METHOD → customization_quests_common.qpc.getTotalCount (Runtime class dictionary)
- customization_quests_common.qpc — DECLARES_METHOD → customization_quests_common.qpc.getUnlockedCount (Runtime class dictionary)
- customization_quests_common.qpc — DECLARES_METHOD → customization_quests_common.qpc.getUnlocks (Runtime class dictionary)
- customization_quests_common.qpc — DECLARES_METHOD → customization_quests_common.qpc.isEverythingUnlocked (Runtime class dictionary)
- customization_quests_common.qpc — DECLARES_METHOD → customization_quests_common.qpc.isGroupConcurrent (Runtime class dictionary)
- customization_quests_common.qpc — DECLARES_METHOD → customization_quests_common.qpc.isGroupKnown (Runtime class dictionary)
- customization_quests_common.qpc — DECLARES_METHOD → customization_quests_common.qpc.iterateItems (Runtime class dictionary)
- customization_quests_common.qpc — INHERITS → __builtin__.object (Runtime class __bases__)
- customization_quests_common — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:08Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 22 relationships.
