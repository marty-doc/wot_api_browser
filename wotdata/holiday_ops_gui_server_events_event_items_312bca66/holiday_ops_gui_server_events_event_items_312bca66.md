# holiday_ops.gui.server_events.event_items runtime API

- Module: holiday_ops.gui.server_events.event_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:16Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### holiday_ops.gui.server_events.event_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CelebrityQuest", 
    "CelebrityQuestBuilder", 
    "IQuestBuilder", 
    "Quest", 
    "absolute_import", 
    "isCelebrityQuest"
  ]
}

### holiday_ops.gui.server_events.event_items.CelebrityQuest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### holiday_ops.gui.server_events.event_items.CelebrityQuestBuilder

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

### holiday_ops.gui.server_events.event_items.CelebrityQuestBuilder.buildQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.CelebrityQuestBuilder"
}

### holiday_ops.gui.server_events.event_items.CelebrityQuestBuilder.isSuitableQuest

- Kind: method
- Signature: (cls, questType, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.CelebrityQuestBuilder"
}

### holiday_ops.gui.server_events.event_items.IQuestBuilder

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

### holiday_ops.gui.server_events.event_items.IQuestBuilder.buildQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.IQuestBuilder"
}

### holiday_ops.gui.server_events.event_items.IQuestBuilder.isSuitableQuest

- Kind: method
- Signature: (cls, questType, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.IQuestBuilder"
}

### holiday_ops.gui.server_events.event_items.Quest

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

### holiday_ops.gui.server_events.event_items.Quest._Quest__checkGroupedCompletion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest._Quest__getVehicleStyleBonuses

- Kind: method
- Signature: (vehiclesData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest._bonusDecorator

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest._checkConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest._checkVehicleConditions

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest.getBonusCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest.getBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest.getChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest.getCompensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest.getConditionsDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest.getGroupType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest.getParents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest.getParentsName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest.getProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest.getProgressExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest.getRawBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest.getSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest.getUserType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest.hasBonusType

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest.hasPremIGRVehBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest.isCompensationPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest.isCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest.isCompletedByGroup

- Kind: method
- Signature: (self, groupByKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest.linkedActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest.postBattleInfo

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest.setChildren

- Kind: method
- Signature: (self, children)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest.setParents

- Kind: method
- Signature: (self, parents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest.setParentsName

- Kind: method
- Signature: (self, parentsName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest.shouldBeShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.Quest.showMissionAction

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

### holiday_ops.gui.server_events.event_items.isCelebrityQuest

- Kind: function
- Signature: (eventID)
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

- holiday_ops.gui.server_events.event_items.CelebrityQuestBuilder — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.CelebrityQuestBuilder.buildQuest (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.CelebrityQuestBuilder — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.CelebrityQuestBuilder.isSuitableQuest (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.CelebrityQuestBuilder — INHERITS → gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- holiday_ops.gui.server_events.event_items.CelebrityQuest — INHERITS → gui.server_events.event_items.Quest (Runtime class __bases__)
- holiday_ops.gui.server_events.event_items.IQuestBuilder — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.IQuestBuilder.buildQuest (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.IQuestBuilder — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.IQuestBuilder.isSuitableQuest (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.IQuestBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest._Quest__checkGroupedCompletion (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest._Quest__getVehicleStyleBonuses (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest._bonusDecorator (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest._checkConditions (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest._checkVehicleConditions (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest.getBonusCount (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest.getBonuses (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest.getChildren (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest.getCompensation (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest.getConditionsDescription (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest.getGroupType (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest.getParents (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest.getParentsName (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest.getProgressData (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest.getProgressExpiryTime (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest.getRawBonuses (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest.getSuitableVehicles (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest.getUserType (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest.hasBonusType (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest.hasPremIGRVehBonus (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest.isAvailable (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest.isCompensationPossible (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest.isCompleted (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest.isCompletedByGroup (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest.postBattleInfo (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest.setChildren (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest.setParents (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest.setParentsName (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest.shouldBeShown (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_METHOD → holiday_ops.gui.server_events.event_items.Quest.showMissionAction (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest — DECLARES_PROPERTY → holiday_ops.gui.server_events.event_items.Quest.linkedActions (Runtime property descriptor)
- holiday_ops.gui.server_events.event_items.Quest — INHERITS → gui.server_events.event_items.ServerEventAbstract (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:16Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 39 relationships.
