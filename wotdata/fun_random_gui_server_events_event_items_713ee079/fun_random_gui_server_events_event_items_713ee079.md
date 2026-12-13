# fun_random.gui.server_events.event_items runtime API

- Module: fun_random.gui.server_events.event_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:32Z
- Symbols: 75
- Resources: 0

## Runtime symbols

### fun_random.gui.server_events.event_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "FEP_PROGRESSION_ALT_TRIGGER_QUEST_ID", 
    "FEP_PROGRESSION_TRIGGER_QUEST_ID", 
    "FEP_PROGRESSION_UNLIMITED_ALT_TRIGGER_QUEST_ID", 
    "FEP_PROGRESSION_UNLIMITED_TRIGGER_QUEST_ID", 
    "FunProgressionTriggerQuest", 
    "FunProgressionTriggerQuestBuilder", 
    "FunProgressionUnlimitedTriggerQuest", 
    "FunProgressionUnlimitedTriggerQuestBuilder", 
    "FunProgressionWatcher", 
    "IQuestBuilder", 
    "PROGRESSION_COUNTER_TEMPLATE", 
    "PROGRESSION_UNLIMITED_COUNTER_TEMPLATE", 
    "Quest", 
    "absolute_import", 
    "getIdByTrigger", 
    "getProgressionNameByTrigger", 
    "hasActiveProgression", 
    "isFunProgressionTrigger", 
    "isFunProgressionUnlimitedTrigger", 
    "viewitems"
  ]
}

### fun_random.gui.server_events.event_items.FEP_PROGRESSION_ALT_TRIGGER_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.server_events.event_items.FEP_PROGRESSION_TRIGGER_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.server_events.event_items.FEP_PROGRESSION_UNLIMITED_ALT_TRIGGER_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.server_events.event_items.FEP_PROGRESSION_UNLIMITED_TRIGGER_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "ALT_TRIGGER_QUEST_ID", 
    "COUNTER_TEMPLATE", 
    "MAIN_TRIGGER_QUEST_ID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "findAndSaveAltQuest", 
    "getAltQuest", 
    "getBonusCounterNumber", 
    "getCurrentProgress", 
    "getDetailedProgress", 
    "getEarnedPoints", 
    "getQuestCondition", 
    "getTotalProgress", 
    "isCompleted", 
    "isForActiveProgression", 
    "isMain", 
    "isShowedPostBattle", 
    "showMissionAction"
  ], 
  "bases": [
    "gui.server_events.event_items.Quest", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.findAndSaveAltQuest

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
}

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getAltQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
}

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getBonusCounterNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
}

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
}

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getDetailedProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
}

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getEarnedPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
}

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getQuestCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
}

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getTotalProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
}

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.isCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
}

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.isForActiveProgression

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
}

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.isMain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
}

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.isShowedPostBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
}

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.showMissionAction

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
}

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuestBuilder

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

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuestBuilder.buildQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuestBuilder"
}

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuestBuilder.isSuitableQuest

- Kind: method
- Signature: (cls, questType, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuestBuilder"
}

### fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALT_TRIGGER_QUEST_ID", 
    "COUNTER_TEMPLATE", 
    "MAIN_TRIGGER_QUEST_ID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getQuestCondition"
  ], 
  "bases": [
    "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
  ]
}

### fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuest.getQuestCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuest"
}

### fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuestBuilder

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

### fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuestBuilder.buildQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuestBuilder"
}

### fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuestBuilder.isSuitableQuest

- Kind: method
- Signature: (cls, questType, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuestBuilder"
}

### fun_random.gui.server_events.event_items.FunProgressionWatcher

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

### fun_random.gui.server_events.event_items.FunProgressionWatcher.getActiveProgression

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionWatcher"
}

### fun_random.gui.server_events.event_items.FunProgressionWatcher.showActiveProgressionPage

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionWatcher"
}

### fun_random.gui.server_events.event_items.FunProgressionWatcher.startProgressionListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionWatcher"
}

### fun_random.gui.server_events.event_items.FunProgressionWatcher.stopProgressionListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionWatcher"
}

### fun_random.gui.server_events.event_items.IQuestBuilder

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

### fun_random.gui.server_events.event_items.IQuestBuilder.buildQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.IQuestBuilder"
}

### fun_random.gui.server_events.event_items.IQuestBuilder.isSuitableQuest

- Kind: method
- Signature: (cls, questType, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.IQuestBuilder"
}

### fun_random.gui.server_events.event_items.PROGRESSION_COUNTER_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.server_events.event_items.PROGRESSION_UNLIMITED_COUNTER_TEMPLATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.server_events.event_items.Quest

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

### fun_random.gui.server_events.event_items.Quest._Quest__checkGroupedCompletion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest._Quest__getVehicleStyleBonuses

- Kind: method
- Signature: (vehiclesData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest._bonusDecorator

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest._checkConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest._checkVehicleConditions

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest.getBonusCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest.getBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest.getChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest.getCompensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest.getConditionsDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest.getGroupType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest.getParents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest.getParentsName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest.getProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest.getProgressExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest.getRawBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest.getSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest.getUserType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest.hasBonusType

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest.hasPremIGRVehBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest.isCompensationPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest.isCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest.isCompletedByGroup

- Kind: method
- Signature: (self, groupByKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest.linkedActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest.postBattleInfo

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest.setChildren

- Kind: method
- Signature: (self, children)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest.setParents

- Kind: method
- Signature: (self, parents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest.setParentsName

- Kind: method
- Signature: (self, parentsName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest.shouldBeShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.Quest.showMissionAction

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

### fun_random.gui.server_events.event_items.getIdByTrigger

- Kind: function
- Signature: (triggerQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.server_events.event_items.getProgressionNameByTrigger

- Kind: function
- Signature: (triggerQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.server_events.event_items.hasActiveProgression

- Kind: function
- Signature: (defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.server_events.event_items.isFunProgressionTrigger

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.server_events.event_items.isFunProgressionUnlimitedTrigger

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.server_events.event_items.viewitems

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

- fun_random.gui.server_events.event_items.FunProgressionTriggerQuestBuilder — DECLARES_METHOD → fun_random.gui.server_events.event_items.FunProgressionTriggerQuestBuilder.buildQuest (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuestBuilder — DECLARES_METHOD → fun_random.gui.server_events.event_items.FunProgressionTriggerQuestBuilder.isSuitableQuest (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuestBuilder — INHERITS → gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest — DECLARES_METHOD → fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.findAndSaveAltQuest (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest — DECLARES_METHOD → fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getAltQuest (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest — DECLARES_METHOD → fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getBonusCounterNumber (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest — DECLARES_METHOD → fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getCurrentProgress (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest — DECLARES_METHOD → fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getDetailedProgress (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest — DECLARES_METHOD → fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getEarnedPoints (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest — DECLARES_METHOD → fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getQuestCondition (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest — DECLARES_METHOD → fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getTotalProgress (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest — DECLARES_METHOD → fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.isCompleted (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest — DECLARES_METHOD → fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.isForActiveProgression (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest — DECLARES_METHOD → fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.isMain (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest — DECLARES_METHOD → fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.isShowedPostBattle (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest — DECLARES_METHOD → fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.showMissionAction (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest — INHERITS → fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest — INHERITS → gui.server_events.event_items.Quest (Runtime class __bases__)
- fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuestBuilder — DECLARES_METHOD → fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuestBuilder.buildQuest (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuestBuilder — DECLARES_METHOD → fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuestBuilder.isSuitableQuest (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuestBuilder — INHERITS → gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuest — DECLARES_METHOD → fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuest.getQuestCondition (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuest — INHERITS → fun_random.gui.server_events.event_items.FunProgressionTriggerQuest (Runtime class __bases__)
- fun_random.gui.server_events.event_items.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.server_events.event_items.FunProgressionWatcher.getActiveProgression (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.server_events.event_items.FunProgressionWatcher.showActiveProgressionPage (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.server_events.event_items.FunProgressionWatcher.startProgressionListening (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.server_events.event_items.FunProgressionWatcher.stopProgressionListening (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.server_events.event_items.IQuestBuilder — DECLARES_METHOD → fun_random.gui.server_events.event_items.IQuestBuilder.buildQuest (Runtime class dictionary)
- fun_random.gui.server_events.event_items.IQuestBuilder — DECLARES_METHOD → fun_random.gui.server_events.event_items.IQuestBuilder.isSuitableQuest (Runtime class dictionary)
- fun_random.gui.server_events.event_items.IQuestBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest._Quest__checkGroupedCompletion (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest._Quest__getVehicleStyleBonuses (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest._bonusDecorator (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest._checkConditions (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest._checkVehicleConditions (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest.getBonusCount (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest.getBonuses (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest.getChildren (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest.getCompensation (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest.getConditionsDescription (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest.getGroupType (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest.getParents (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest.getParentsName (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest.getProgressData (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest.getProgressExpiryTime (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest.getRawBonuses (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest.getSuitableVehicles (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest.getUserType (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest.hasBonusType (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest.hasPremIGRVehBonus (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest.isAvailable (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest.isCompensationPossible (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest.isCompleted (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest.isCompletedByGroup (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest.postBattleInfo (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest.setChildren (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest.setParents (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest.setParentsName (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest.shouldBeShown (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_METHOD → fun_random.gui.server_events.event_items.Quest.showMissionAction (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest — DECLARES_PROPERTY → fun_random.gui.server_events.event_items.Quest.linkedActions (Runtime property descriptor)
- fun_random.gui.server_events.event_items.Quest — INHERITS → gui.server_events.event_items.ServerEventAbstract (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:32Z | runtime_introspection | Read-only REPL inventory: 75 symbols and 63 relationships.
