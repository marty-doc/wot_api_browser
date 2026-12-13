# grinch_progression.gui.server_events.event_items runtime API

- Module: grinch_progression.gui.server_events.event_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:56Z
- Symbols: 75
- Resources: 0

## Runtime symbols

### grinch_progression.gui.server_events.event_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "AccountRequirements", 
    "EVENT_TYPE", 
    "GRINCH_PROGRESSION_QUEST_PREFIX", 
    "GRINCH_TOKEN_STYLE_BY_ID", 
    "GrinchAccountRequirements", 
    "GrinchQuest", 
    "GrinchQuestBuilder", 
    "GrinchToken", 
    "IQuestBuilder", 
    "Quest", 
    "Token", 
    "TokenComplex", 
    "absolute_import", 
    "registerGrinchQuestBuilder", 
    "typing"
  ]
}

### grinch_progression.gui.server_events.event_items.AccountRequirements

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_handleCondition", 
    "clearItemsCache", 
    "getTokens", 
    "hasIGRCondition", 
    "isAvailable"
  ], 
  "bases": [
    "gui.server_events.parsers.ConditionsParser"
  ]
}

### grinch_progression.gui.server_events.event_items.AccountRequirements._handleCondition

- Kind: method
- Signature: (self, name, data, uniqueName, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.AccountRequirements"
}

### grinch_progression.gui.server_events.event_items.AccountRequirements.clearItemsCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.AccountRequirements"
}

### grinch_progression.gui.server_events.event_items.AccountRequirements.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.AccountRequirements"
}

### grinch_progression.gui.server_events.event_items.AccountRequirements.hasIGRCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.AccountRequirements"
}

### grinch_progression.gui.server_events.event_items.AccountRequirements.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.AccountRequirements"
}

### grinch_progression.gui.server_events.event_items.EVENT_TYPE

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

### grinch_progression.gui.server_events.event_items.GRINCH_PROGRESSION_QUEST_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_progression.gui.server_events.event_items.GRINCH_TOKEN_STYLE_BY_ID

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.dict"
}

### grinch_progression.gui.server_events.event_items.GrinchAccountRequirements

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_handleCondition"
  ], 
  "bases": [
    "gui.server_events.parsers.AccountRequirements"
  ]
}

### grinch_progression.gui.server_events.event_items.GrinchAccountRequirements._handleCondition

- Kind: method
- Signature: (self, name, data, uniqueName, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.GrinchAccountRequirements"
}

### grinch_progression.gui.server_events.event_items.GrinchQuest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.server_events.event_items.Quest"
  ]
}

### grinch_progression.gui.server_events.event_items.GrinchQuestBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "buildQuest", 
    "isSuitableQuest"
  ], 
  "bases": [
    "gui.server_events.event_items.IQuestBuilder"
  ]
}

### grinch_progression.gui.server_events.event_items.GrinchQuestBuilder.buildQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.GrinchQuestBuilder"
}

### grinch_progression.gui.server_events.event_items.GrinchQuestBuilder.isSuitableQuest

- Kind: method
- Signature: (cls, questType, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.GrinchQuestBuilder"
}

### grinch_progression.gui.server_events.event_items.GrinchToken

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.server_events.conditions.Token"
  ]
}

### grinch_progression.gui.server_events.event_items.IQuestBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "buildQuest", 
    "isSuitableQuest"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression.gui.server_events.event_items.IQuestBuilder.buildQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.IQuestBuilder"
}

### grinch_progression.gui.server_events.event_items.IQuestBuilder.isSuitableQuest

- Kind: method
- Signature: (cls, questType, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.IQuestBuilder"
}

### grinch_progression.gui.server_events.event_items.Quest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "_Quest__checkGroupedCompletion", 
    "_Quest__getVehicleStyleBonuses", 
    "_Quest__linkedActions", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_bonusDecorator", 
    "_checkConditions", 
    "_checkVehicleConditions", 
    "_children", 
    "_conditions", 
    "_data", 
    "_groupID", 
    "_id", 
    "_meta", 
    "_parents", 
    "_parentsName", 
    "_progress", 
    "accountReqs", 
    "bonusCond", 
    "eventsCache", 
    "getBonusCount", 
    "getBonuses", 
    "getChildren", 
    "getCompensation", 
    "getConditionsDescription", 
    "getGroupType", 
    "getParents", 
    "getParentsName", 
    "getProgressData", 
    "getProgressExpiryTime", 
    "getRawBonuses", 
    "getSuitableVehicles", 
    "getUserType", 
    "hasBonusType", 
    "hasPremIGRVehBonus", 
    "isAvailable", 
    "isCompensationPossible", 
    "isCompleted", 
    "isCompletedByGroup", 
    "itemsCache", 
    "linkedActions", 
    "lobbyContext", 
    "postBattleCond", 
    "postBattleInfo", 
    "preBattleCond", 
    "setChildren", 
    "setParents", 
    "setParentsName", 
    "shouldBeShown", 
    "showMissionAction", 
    "vehicleReqs"
  ], 
  "bases": [
    "gui.server_events.event_items.ServerEventAbstract"
  ]
}

### grinch_progression.gui.server_events.event_items.Quest._Quest__checkGroupedCompletion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest._Quest__getVehicleStyleBonuses

- Kind: method
- Signature: (vehiclesData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest._bonusDecorator

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest._checkConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest._checkVehicleConditions

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest.getBonusCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest.getBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest.getChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest.getCompensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest.getConditionsDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest.getGroupType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest.getParents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest.getParentsName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest.getProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest.getProgressExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest.getRawBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest.getSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest.getUserType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest.hasBonusType

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest.hasPremIGRVehBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest.isCompensationPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest.isCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest.isCompletedByGroup

- Kind: method
- Signature: (self, groupByKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest.linkedActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest.postBattleInfo

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest.setChildren

- Kind: method
- Signature: (self, children)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest.setParents

- Kind: method
- Signature: (self, parents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest.setParentsName

- Kind: method
- Signature: (self, parentsName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest.shouldBeShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Quest.showMissionAction

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

### grinch_progression.gui.server_events.event_items.Token

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable", 
    "eventsCache", 
    "getConsumeCount", 
    "getID", 
    "getImage", 
    "getNeededCount", 
    "getReceivedCount", 
    "getStyleID", 
    "getUserName", 
    "getWebID", 
    "isConsumable", 
    "isDailyQuest", 
    "isDisplayable", 
    "isOnSale", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Requirement"
  ]
}

### grinch_progression.gui.server_events.event_items.Token._isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

### grinch_progression.gui.server_events.event_items.Token.getConsumeCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

### grinch_progression.gui.server_events.event_items.Token.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

### grinch_progression.gui.server_events.event_items.Token.getImage

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

### grinch_progression.gui.server_events.event_items.Token.getNeededCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

### grinch_progression.gui.server_events.event_items.Token.getReceivedCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

### grinch_progression.gui.server_events.event_items.Token.getStyleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

### grinch_progression.gui.server_events.event_items.Token.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

### grinch_progression.gui.server_events.event_items.Token.getWebID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

### grinch_progression.gui.server_events.event_items.Token.isConsumable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

### grinch_progression.gui.server_events.event_items.Token.isDailyQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

### grinch_progression.gui.server_events.event_items.Token.isDisplayable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

### grinch_progression.gui.server_events.event_items.Token.isOnSale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

### grinch_progression.gui.server_events.event_items.Token.negate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

### grinch_progression.gui.server_events.event_items.TokenComplex

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TokenComplex(isDisplayable, styleID, webID)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isDisplayable", 
    "styleID", 
    "webID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### grinch_progression.gui.server_events.event_items.TokenComplex._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.TokenComplex"
}

### grinch_progression.gui.server_events.event_items.TokenComplex._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TokenComplex object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.TokenComplex"
}

### grinch_progression.gui.server_events.event_items.TokenComplex._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TokenComplex object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.event_items.TokenComplex"
}

### grinch_progression.gui.server_events.event_items.TokenComplex.isDisplayable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.server_events.event_items.TokenComplex"
}

### grinch_progression.gui.server_events.event_items.TokenComplex.styleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.server_events.event_items.TokenComplex"
}

### grinch_progression.gui.server_events.event_items.TokenComplex.webID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.server_events.event_items.TokenComplex"
}

### grinch_progression.gui.server_events.event_items.registerGrinchQuestBuilder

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

- grinch_progression.gui.server_events.event_items.AccountRequirements — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.AccountRequirements._handleCondition (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.AccountRequirements — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.AccountRequirements.clearItemsCache (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.AccountRequirements — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.AccountRequirements.getTokens (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.AccountRequirements — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.AccountRequirements.hasIGRCondition (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.AccountRequirements — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.AccountRequirements.isAvailable (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.AccountRequirements — INHERITS → gui.server_events.parsers.ConditionsParser (Runtime class __bases__)
- grinch_progression.gui.server_events.event_items.GrinchAccountRequirements — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.GrinchAccountRequirements._handleCondition (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.GrinchAccountRequirements — INHERITS → gui.server_events.parsers.AccountRequirements (Runtime class __bases__)
- grinch_progression.gui.server_events.event_items.GrinchQuestBuilder — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.GrinchQuestBuilder.buildQuest (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.GrinchQuestBuilder — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.GrinchQuestBuilder.isSuitableQuest (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.GrinchQuestBuilder — INHERITS → gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- grinch_progression.gui.server_events.event_items.GrinchQuest — INHERITS → gui.server_events.event_items.Quest (Runtime class __bases__)
- grinch_progression.gui.server_events.event_items.GrinchToken — INHERITS → gui.server_events.conditions.Token (Runtime class __bases__)
- grinch_progression.gui.server_events.event_items.IQuestBuilder — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.IQuestBuilder.buildQuest (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.IQuestBuilder — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.IQuestBuilder.isSuitableQuest (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.IQuestBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest._Quest__checkGroupedCompletion (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest._Quest__getVehicleStyleBonuses (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest._bonusDecorator (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest._checkConditions (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest._checkVehicleConditions (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest.getBonusCount (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest.getBonuses (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest.getChildren (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest.getCompensation (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest.getConditionsDescription (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest.getGroupType (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest.getParents (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest.getParentsName (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest.getProgressData (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest.getProgressExpiryTime (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest.getRawBonuses (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest.getSuitableVehicles (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest.getUserType (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest.hasBonusType (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest.hasPremIGRVehBonus (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest.isAvailable (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest.isCompensationPossible (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest.isCompleted (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest.isCompletedByGroup (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest.postBattleInfo (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest.setChildren (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest.setParents (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest.setParentsName (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest.shouldBeShown (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Quest.showMissionAction (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest — DECLARES_PROPERTY → grinch_progression.gui.server_events.event_items.Quest.linkedActions (Runtime property descriptor)
- grinch_progression.gui.server_events.event_items.Quest — INHERITS → gui.server_events.event_items.ServerEventAbstract (Runtime class __bases__)
- grinch_progression.gui.server_events.event_items.TokenComplex — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.TokenComplex._asdict (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.TokenComplex — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.TokenComplex._make (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.TokenComplex — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.TokenComplex._replace (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.TokenComplex — DECLARES_PROPERTY → grinch_progression.gui.server_events.event_items.TokenComplex.isDisplayable (Runtime property descriptor)
- grinch_progression.gui.server_events.event_items.TokenComplex — DECLARES_PROPERTY → grinch_progression.gui.server_events.event_items.TokenComplex.styleID (Runtime property descriptor)
- grinch_progression.gui.server_events.event_items.TokenComplex — DECLARES_PROPERTY → grinch_progression.gui.server_events.event_items.TokenComplex.webID (Runtime property descriptor)
- grinch_progression.gui.server_events.event_items.TokenComplex — INHERITS → __builtin__.tuple (Runtime class __bases__)
- grinch_progression.gui.server_events.event_items.Token — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Token._isAvailable (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Token.getConsumeCount (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Token.getID (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Token.getImage (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Token.getNeededCount (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Token.getReceivedCount (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Token.getStyleID (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Token.getUserName (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Token.getWebID (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Token.isConsumable (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Token.isDailyQuest (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Token.isDisplayable (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Token.isOnSale (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token — DECLARES_METHOD → grinch_progression.gui.server_events.event_items.Token.negate (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token — INHERITS → gui.server_events.conditions._Requirement (Runtime class __bases__)
- grinch_progression.gui.server_events.event_items — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:26Z | runtime_introspection | Read-only REPL inventory: 75 symbols and 71 relationships.
