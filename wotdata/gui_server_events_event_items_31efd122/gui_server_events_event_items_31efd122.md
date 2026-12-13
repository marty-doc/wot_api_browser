# gui.server_events.event_items runtime API

- Module: gui.server_events.event_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:51Z
- Symbols: 700
- Resources: 0

## Runtime symbols

### gui.server_events.event_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 118, 
  "attribute_names": [
    "ABCMeta", 
    "ACHIEVEMENT_BLOCK", 
    "AccountRequirements", 
    "Action", 
    "ActionData", 
    "BATTLE_MATTERS_COMPENSATION_QUEST_ID", 
    "BATTLE_MATTERS_INTERMEDIATE_QUEST_ID", 
    "BATTLE_MATTERS_QUEST_ID", 
    "BattleMattersQuest", 
    "BattleMattersQuestBuilder", 
    "BattleMattersTokenQuest", 
    "BattleMattersTokenQuestBuilder", 
    "BonusConditions", 
    "CONTITIONS_SCOPE", 
    "DEFAULTS_GROUPS", 
    "DISPLAY_TYPE", 
    "DailyEpicTokenQuest", 
    "DailyQuest", 
    "DailyQuestBuilder", 
    "DailyTokenQuestBuilder", 
    "Group", 
    "GroupQuestBuilder", 
    "IConnectionManager", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "IQuestBuilder", 
    "LOG_ERROR", 
    "MapsTrainingPostBattleConditions", 
    "MapsTrainingQuest", 
    "MapsTrainingQuestBuilder", 
    "MotiveQuest", 
    "MotiveQuestBuilder", 
    "NEWBIES_QUESTS_PASS_TOKEN", 
    "PERSONAL_MISSIONS", 
    "PERSONAL_MISSIONS_30", 
    "PM3_ROLE_TO_ICON_NAME", 
    "PMCampaign", 
    "PMOperation", 
    "PM_BRANCH", 
    "PM_BRANCH_TO_FINAL_PAWN_COST", 
    "PM_FLAG", 
    "PersonalMission", 
    "PersonalMissionsProgressRequester", 
    "PersonalQuest", 
    "PersonalQuestBuilder", 
    "PostBattleConditions", 
    "PreBattleConditions", 
    "PremiumQuest", 
    "PremiumQuestBuilder", 
    "QUESTS", 
    "QUEST_PROGRESS_STATE", 
    "Quest", 
    "R", 
    "RES_ICONS", 
    "RankedQuest", 
    "RankedQuestBuilder", 
    "ServerEventAbstract", 
    "SimpleBonus", 
    "TOKEN_SHOP", 
    "TokenQuest", 
    "TokenQuestAccountRequirements", 
    "TokenQuestBuilder", 
    "VEHICLE_TYPES_ORDER", 
    "ValidationResult", 
    "Vehicle", 
    "VehicleRequirements", 
    "WeeklyQuest", 
    "WeeklyQuestBuilder", 
    "WeeklyQuestInfo", 
    "_PMS", 
    "_getConditionLbl", 
    "_getTileIconPath", 
    "_isBattleMattersQuestAvailable", 
    "_logger", 
    "backport", 
    "compareBonuses", 
    "compareModifiers", 
    "constants", 
    "createAction", 
    "createQuest", 
    "dependency", 
    "events_helpers", 
    "findFirst", 
    "finders", 
    "first", 
    "getBonuses", 
    "getGroupTypeByID", 
    "getIdxFromQuestID", 
    "getLinkedActionID", 
    "getLocalizedData", 
    "getModifierObj", 
    "getQualificationBattlesCountFromID", 
    "getQuestConfig", 
    "getTileGrayOverIconPath", 
    "getTileGrayUpIconPath", 
    "getTileNormalOverIconPath", 
    "getTileNormalUpIconPath", 
    "i18n", 
    "isDailyQuest", 
    "isPremium", 
    "isQualificationQuestID", 
    "isWeeklyQuest", 
    "logging", 
    "namedtuple", 
    "nations", 
    "operator", 
    "registerQuestBuilders", 
    "time", 
    "time_utils", 
    "typing", 
    "viewvalues"
  ]
}

### gui.server_events.event_items.ABCMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_invalidation_counter", 
    "_dump_registry", 
    "register"
  ], 
  "bases": [
    "__builtin__.type"
  ]
}

### gui.server_events.event_items.ABCMeta._dump_registry

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ABCMeta"
}

### gui.server_events.event_items.ABCMeta.register

- Kind: method
- Signature: (cls, subclass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ABCMeta"
}

### gui.server_events.event_items.ACHIEVEMENT_BLOCK

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CLAN", 
    "CLIENT", 
    "EPIC_BATTLE", 
    "FALLOUT", 
    "FORT", 
    "HISTORICAL", 
    "RARE", 
    "RATED_7X7", 
    "SINGLE", 
    "SINGLE_7X7", 
    "STEAM", 
    "TEAM_7X7", 
    "TOTAL", 
    "UNIQUE"
  ], 
  "bases": []
}

### gui.server_events.event_items.AccountRequirements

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

### gui.server_events.event_items.AccountRequirements._handleCondition

- Kind: method
- Signature: (self, name, data, uniqueName, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.AccountRequirements"
}

### gui.server_events.event_items.AccountRequirements.clearItemsCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.AccountRequirements"
}

### gui.server_events.event_items.AccountRequirements.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.AccountRequirements"
}

### gui.server_events.event_items.AccountRequirements.hasIGRCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.AccountRequirements"
}

### gui.server_events.event_items.AccountRequirements.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.AccountRequirements"
}

### gui.server_events.event_items.Action

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_Action__linkedQuests", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_data", 
    "_groupID", 
    "_id", 
    "getActions", 
    "getModifiers", 
    "getModifiersDict", 
    "getUserType", 
    "linkedQuests"
  ], 
  "bases": [
    "gui.server_events.event_items.ServerEventAbstract"
  ]
}

### gui.server_events.event_items.Action.getActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Action"
}

### gui.server_events.event_items.Action.getModifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Action"
}

### gui.server_events.event_items.Action.getModifiersDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Action"
}

### gui.server_events.event_items.Action.getUserType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Action"
}

### gui.server_events.event_items.Action.linkedQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.server_events.event_items.Action"
}

### gui.server_events.event_items.ActionData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ActionData(discountObj, priority, uiDecoration)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "discountObj", 
    "priority", 
    "uiDecoration"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.server_events.event_items.ActionData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ActionData"
}

### gui.server_events.event_items.ActionData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ActionData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ActionData"
}

### gui.server_events.event_items.ActionData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ActionData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ActionData"
}

### gui.server_events.event_items.ActionData.discountObj

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.ActionData"
}

### gui.server_events.event_items.ActionData.priority

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.ActionData"
}

### gui.server_events.event_items.ActionData.uiDecoration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.ActionData"
}

### gui.server_events.event_items.BATTLE_MATTERS_COMPENSATION_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.event_items.BATTLE_MATTERS_INTERMEDIATE_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.event_items.BATTLE_MATTERS_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.event_items.BattleMattersQuest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_checkConditions", 
    "getConditionLbl", 
    "getDescription", 
    "getOrder", 
    "getUserName"
  ], 
  "bases": [
    "gui.server_events.event_items.Quest"
  ]
}

### gui.server_events.event_items.BattleMattersQuest._checkConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.BattleMattersQuest"
}

### gui.server_events.event_items.BattleMattersQuest.getConditionLbl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.BattleMattersQuest"
}

### gui.server_events.event_items.BattleMattersQuest.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.BattleMattersQuest"
}

### gui.server_events.event_items.BattleMattersQuest.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.BattleMattersQuest"
}

### gui.server_events.event_items.BattleMattersQuest.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.BattleMattersQuest"
}

### gui.server_events.event_items.BattleMattersQuestBuilder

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

### gui.server_events.event_items.BattleMattersQuestBuilder.buildQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.BattleMattersQuestBuilder"
}

### gui.server_events.event_items.BattleMattersQuestBuilder.isSuitableQuest

- Kind: method
- Signature: (cls, questType, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.BattleMattersQuestBuilder"
}

### gui.server_events.event_items.BattleMattersTokenQuest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_checkConditions", 
    "getConditionLbl", 
    "getDescription", 
    "getOrder", 
    "getUserName"
  ], 
  "bases": [
    "gui.server_events.event_items.TokenQuest"
  ]
}

### gui.server_events.event_items.BattleMattersTokenQuest._checkConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.BattleMattersTokenQuest"
}

### gui.server_events.event_items.BattleMattersTokenQuest.getConditionLbl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.BattleMattersTokenQuest"
}

### gui.server_events.event_items.BattleMattersTokenQuest.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.BattleMattersTokenQuest"
}

### gui.server_events.event_items.BattleMattersTokenQuest.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.BattleMattersTokenQuest"
}

### gui.server_events.event_items.BattleMattersTokenQuest.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.BattleMattersTokenQuest"
}

### gui.server_events.event_items.BattleMattersTokenQuestBuilder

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

### gui.server_events.event_items.BattleMattersTokenQuestBuilder.buildQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.BattleMattersTokenQuestBuilder"
}

### gui.server_events.event_items.BattleMattersTokenQuestBuilder.isSuitableQuest

- Kind: method
- Signature: (cls, questType, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.BattleMattersTokenQuestBuilder"
}

### gui.server_events.event_items.BonusConditions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_handleCondition", 
    "getBonusLimit", 
    "getGroupByValue", 
    "getProgress", 
    "isDaily", 
    "isGroupProgressCompleted", 
    "isInRow", 
    "isWeekly", 
    "itemsCache"
  ], 
  "bases": [
    "gui.server_events.parsers.ConditionsParser"
  ]
}

### gui.server_events.event_items.BonusConditions._handleCondition

- Kind: method
- Signature: (self, name, data, uniqueName, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.BonusConditions"
}

### gui.server_events.event_items.BonusConditions.getBonusLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.BonusConditions"
}

### gui.server_events.event_items.BonusConditions.getGroupByValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.BonusConditions"
}

### gui.server_events.event_items.BonusConditions.getProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.BonusConditions"
}

### gui.server_events.event_items.BonusConditions.isDaily

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.BonusConditions"
}

### gui.server_events.event_items.BonusConditions.isGroupProgressCompleted

- Kind: method
- Signature: (self, groupByKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.BonusConditions"
}

### gui.server_events.event_items.BonusConditions.isInRow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.BonusConditions"
}

### gui.server_events.event_items.BonusConditions.isWeekly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.BonusConditions"
}

### gui.server_events.event_items.CONTITIONS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DIFF", 
    "FULL", 
    "MAIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.event_items.DEFAULTS_GROUPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "FOR_CURRENT_VEHICLE", 
    "MARATHON_QUESTS", 
    "MOTIVE_QUESTS", 
    "PREMIUM_QUESTS", 
    "REGULAR_GROUPED_QUESTS", 
    "UNGROUPED_ACTIONS", 
    "UNGROUPED_QUESTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.event_items.DISPLAY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BIATHLON", 
    "COUNTER", 
    "LIMITED", 
    "NONE", 
    "SERIES", 
    "SIMPLE"
  ], 
  "bases": []
}

### gui.server_events.event_items.DailyEpicTokenQuest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getDescription", 
    "getUserName"
  ], 
  "bases": [
    "gui.server_events.event_items.TokenQuest"
  ]
}

### gui.server_events.event_items.DailyEpicTokenQuest.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.DailyEpicTokenQuest"
}

### gui.server_events.event_items.DailyEpicTokenQuest.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.DailyEpicTokenQuest"
}

### gui.server_events.event_items.DailyQuest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getLevel", 
    "getSortKey", 
    "getUserName", 
    "isBonus"
  ], 
  "bases": [
    "gui.server_events.event_items.Quest"
  ]
}

### gui.server_events.event_items.DailyQuest.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.DailyQuest"
}

### gui.server_events.event_items.DailyQuest.getSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.DailyQuest"
}

### gui.server_events.event_items.DailyQuest.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.DailyQuest"
}

### gui.server_events.event_items.DailyQuest.isBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.DailyQuest"
}

### gui.server_events.event_items.DailyQuestBuilder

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

### gui.server_events.event_items.DailyQuestBuilder.buildQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.DailyQuestBuilder"
}

### gui.server_events.event_items.DailyQuestBuilder.isSuitableQuest

- Kind: method
- Signature: (cls, questType, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.DailyQuestBuilder"
}

### gui.server_events.event_items.DailyTokenQuestBuilder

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

### gui.server_events.event_items.DailyTokenQuestBuilder.buildQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.DailyTokenQuestBuilder"
}

### gui.server_events.event_items.DailyTokenQuestBuilder.isSuitableQuest

- Kind: method
- Signature: (cls, questType, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.DailyTokenQuestBuilder"
}

### gui.server_events.event_items.Group

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_data", 
    "_groupID", 
    "_id", 
    "getGroupContent", 
    "getGroupEvents", 
    "getLinkedAction", 
    "getMainQuest", 
    "getUserName", 
    "isMapsTrainingQuest", 
    "isMarathon", 
    "isPremium", 
    "isRegularQuest"
  ], 
  "bases": [
    "gui.server_events.event_items.ServerEventAbstract"
  ]
}

### gui.server_events.event_items.Group.getGroupContent

- Kind: method
- Signature: (self, srvEvents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Group"
}

### gui.server_events.event_items.Group.getGroupEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Group"
}

### gui.server_events.event_items.Group.getLinkedAction

- Kind: method
- Signature: (self, actions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Group"
}

### gui.server_events.event_items.Group.getMainQuest

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Group"
}

### gui.server_events.event_items.Group.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Group"
}

### gui.server_events.event_items.Group.isMapsTrainingQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Group"
}

### gui.server_events.event_items.Group.isMarathon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Group"
}

### gui.server_events.event_items.Group.isPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Group"
}

### gui.server_events.event_items.Group.isRegularQuest

- Kind: method
- Signature: (self, additionalCheckers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Group"
}

### gui.server_events.event_items.GroupQuestBuilder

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

### gui.server_events.event_items.GroupQuestBuilder.buildQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.GroupQuestBuilder"
}

### gui.server_events.event_items.GroupQuestBuilder.isSuitableQuest

- Kind: method
- Signature: (cls, questType, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.GroupQuestBuilder"
}

### gui.server_events.event_items.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.event_items.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.IConnectionManager"
}

### gui.server_events.event_items.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.IConnectionManager"
}

### gui.server_events.event_items.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IConnectionManager"
}

### gui.server_events.event_items.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.IConnectionManager"
}

### gui.server_events.event_items.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.IConnectionManager"
}

### gui.server_events.event_items.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IConnectionManager"
}

### gui.server_events.event_items.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IConnectionManager"
}

### gui.server_events.event_items.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IConnectionManager"
}

### gui.server_events.event_items.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IConnectionManager"
}

### gui.server_events.event_items.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IConnectionManager"
}

### gui.server_events.event_items.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IConnectionManager"
}

### gui.server_events.event_items.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.IConnectionManager"
}

### gui.server_events.event_items.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.IConnectionManager"
}

### gui.server_events.event_items.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.IConnectionManager"
}

### gui.server_events.event_items.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.IConnectionManager"
}

### gui.server_events.event_items.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.IConnectionManager"
}

### gui.server_events.event_items.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.IConnectionManager"
}

### gui.server_events.event_items.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IConnectionManager"
}

### gui.server_events.event_items.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IConnectionManager"
}

### gui.server_events.event_items.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IConnectionManager"
}

### gui.server_events.event_items.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IConnectionManager"
}

### gui.server_events.event_items.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.IConnectionManager"
}

### gui.server_events.event_items.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.event_items.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

### gui.server_events.event_items.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.server_events.event_items.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.IItemsCache"
}

### gui.server_events.event_items.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IItemsCache"
}

### gui.server_events.event_items.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IItemsCache"
}

### gui.server_events.event_items.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.IItemsCache"
}

### gui.server_events.event_items.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IItemsCache"
}

### gui.server_events.event_items.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IItemsCache"
}

### gui.server_events.event_items.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.IItemsCache"
}

### gui.server_events.event_items.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.event_items.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

### gui.server_events.event_items.IQuestBuilder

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

### gui.server_events.event_items.IQuestBuilder.buildQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IQuestBuilder"
}

### gui.server_events.event_items.IQuestBuilder.isSuitableQuest

- Kind: method
- Signature: (cls, questType, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.IQuestBuilder"
}

### gui.server_events.event_items.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items.MapsTrainingPostBattleConditions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_handleCondition"
  ], 
  "bases": [
    "gui.server_events.parsers.PostBattleConditions"
  ]
}

### gui.server_events.event_items.MapsTrainingPostBattleConditions._handleCondition

- Kind: method
- Signature: (self, name, data, uniqueName, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.MapsTrainingPostBattleConditions"
}

### gui.server_events.event_items.MapsTrainingQuest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getUserName"
  ], 
  "bases": [
    "gui.server_events.event_items.Quest"
  ]
}

### gui.server_events.event_items.MapsTrainingQuest.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.MapsTrainingQuest"
}

### gui.server_events.event_items.MapsTrainingQuestBuilder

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

### gui.server_events.event_items.MapsTrainingQuestBuilder.buildQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.MapsTrainingQuestBuilder"
}

### gui.server_events.event_items.MapsTrainingQuestBuilder.isSuitableQuest

- Kind: method
- Signature: (cls, questType, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.MapsTrainingQuestBuilder"
}

### gui.server_events.event_items.MotiveQuest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getAwardMsg", 
    "getDescription", 
    "getGroupID", 
    "getParents", 
    "getRequirementsStr", 
    "getTips", 
    "getUserName"
  ], 
  "bases": [
    "gui.server_events.event_items.Quest"
  ]
}

### gui.server_events.event_items.MotiveQuest.getAwardMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.MotiveQuest"
}

### gui.server_events.event_items.MotiveQuest.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.MotiveQuest"
}

### gui.server_events.event_items.MotiveQuest.getGroupID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.MotiveQuest"
}

### gui.server_events.event_items.MotiveQuest.getParents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.MotiveQuest"
}

### gui.server_events.event_items.MotiveQuest.getRequirementsStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.MotiveQuest"
}

### gui.server_events.event_items.MotiveQuest.getTips

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.MotiveQuest"
}

### gui.server_events.event_items.MotiveQuest.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.MotiveQuest"
}

### gui.server_events.event_items.MotiveQuestBuilder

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

### gui.server_events.event_items.MotiveQuestBuilder.buildQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.MotiveQuestBuilder"
}

### gui.server_events.event_items.MotiveQuestBuilder.isSuitableQuest

- Kind: method
- Signature: (cls, questType, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.MotiveQuestBuilder"
}

### gui.server_events.event_items.NEWBIES_QUESTS_PASS_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.server_events.event_items.PERSONAL_MISSIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 264, 
  "attribute_names": [
    "ALLIANCE_0_DETAILS", 
    "ALLIANCE_0_NAME", 
    "ALLIANCE_1_DETAILS", 
    "ALLIANCE_1_NAME", 
    "ALLIANCE_2_DETAILS", 
    "ALLIANCE_2_NAME", 
    "ALLIANCE_3_DETAILS", 
    "ALLIANCE_3_NAME", 
    "ALLIANCE_ALL_DETAILS_ENUM", 
    "ALLIANCE_ALL_NAME_ENUM", 
    "AWARDSSCREEN_ACCEPTBTN_LABEL", 
    "AWARDSSCREEN_CLOSEBTN_LABEL", 
    "AWARDSSCREEN_DESCRIPTION_EMAILCONFIRMATION", 
    "AWARDSSCREEN_HEADER", 
    "AWARDSSCREEN_HEADEREXTRA", 
    "AWARDSSCREEN_HEADER_FULLYCOMPLETED", 
    "AWARDSVIEW_CLOSEBTN_LABEL", 
    "AWARDSVIEW_DESCRIPTION", 
    "AWARDSVIEW_MAINAWARDS_TITLE", 
    "AWARDSVIEW_VEHICLEAWARD_MAINAWARD", 
    "BONUS_DESCR_ALL_ENUM", 
    "BONUS_DESCR_ATTEMPTS_CARD", 
    "BONUS_DESCR_ATTEMPTS_POSTBATTLE", 
    "BONUS_DESCR_PROGRESS_CARD", 
    "BONUS_DESCR_PROGRESS_POSTBATTLE", 
    "BONUS_MULTIPLIER_ATTEMPTS", 
    "BONUS_MULTIPLIER_PROGRESS", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE0", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE1", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE2", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE3", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE_ENUM", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TITLE", 
    "CONDITIONS_BATTLESLEFT_BOTTOMLABEL", 
    "CONDITIONS_BIATHLON_LABEL_ADD", 
    "CONDITIONS_BIATHLON_LABEL_MAIN", 
    "CONDITIONS_COMPLETED_BOTTOMLABEL", 
    "CONDITIONS_COUNTER_LABEL_ADD", 
    "CONDITIONS_COUNTER_LABEL_MAIN", 
    "CONDITIONS_CURRENTPROGRESS_BOTTOMLABEL", 
    "CONDITIONS_FAILED_BOTTOMLABEL", 
    "CONDITIONS_LIMITED_LABEL_ADD", 
    "CONDITIONS_LIMITED_LABEL_MAIN", 
    "CONDITIONS_LIMITER_LABEL", 
    "CONDITIONS_LIMITER_NEW_LABEL", 
    "CONDITIONS_ORGROUP", 
    "CONDITIONS_SERIES_LABEL_ADD", 
    "CONDITIONS_SERIES_LABEL_MAIN", 
    "CONDITIONS_UNLIMITED_LABEL_ADD", 
    "CONDITIONS_UNLIMITED_LABEL_MAIN", 
    "DETAILEDVIEW_COMPLETEBTNLABEL", 
    "DETAILEDVIEW_CONDITIONLABEL", 
    "DETAILEDVIEW_CONDITIONSFULLYLABEL", 
    "DETAILEDVIEW_CONDITIONSLABEL", 
    "DETAILEDVIEW_DISCARDBTNLABEL", 
    "DETAILEDVIEW_INFOPANEL_HEADER", 
    "DETAILEDVIEW_ORCONDITION", 
    "DETAILEDVIEW_RECRUITBTNLABEL", 
    "DETAILEDVIEW_RETRYBTNLABEL", 
    "DETAILEDVIEW_STARTBTNLABEL", 
    "DETAILEDVIEW_STATUS_COMPLETED", 
    "DETAILEDVIEW_STATUS_FULLYCOMPLETED", 
    "DETAILEDVIEW_STATUS_INPROGRESS", 
    "DETAILEDVIEW_STATUS_NA", 
    "DETAILEDVIEW_STATUS_RETURNSHEET", 
    "DETAILEDVIEW_STATUS_SHEETUSED", 
    "DETAILEDVIEW_TOOLTIPS_ADDITIONALCONDITIONS", 
    "DETAILEDVIEW_TOOLTIPS_ADDITIONALCONDITIONS_BODY", 
    "DETAILEDVIEW_TOOLTIPS_ADDITIONALCONDITIONS_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_COMMONCONDITIONS", 
    "DETAILEDVIEW_TOOLTIPS_COMMONCONDITIONS_BODY", 
    "DETAILEDVIEW_TOOLTIPS_COMMONCONDITIONS_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_DISCARDBTN", 
    "DETAILEDVIEW_TOOLTIPS_DISCARDBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_DISCARDBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_DISABLED", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_DISABLED_BODY", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_DISABLED_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_LOCKED", 
    "DETAILEDVIEW_TOOLTIPS_RECRUITBTN", 
    "DETAILEDVIEW_TOOLTIPS_RECRUITBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_RECRUITBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_RETRYBTN", 
    "DETAILEDVIEW_TOOLTIPS_RETRYBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_RETRYBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_RETURNAWARDLISTBTN", 
    "DETAILEDVIEW_TOOLTIPS_RETURNAWARDLISTBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_RETURNAWARDLISTBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_STARTBTN", 
    "DETAILEDVIEW_TOOLTIPS_STARTBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_STARTBTN_HEADER", 
    "FOURFREESHEETSOBTAINEDPOPUP_BUTTON", 
    "FOURFREESHEETSOBTAINEDPOPUP_HEADER", 
    "FOURFREESHEETSOBTAINEDPOPUP_PM2_DESCR", 
    "FOURFREESHEETSOBTAINEDPOPUP_PM2_PAWNEDDESCR", 
    "FOURFREESHEETSOBTAINEDPOPUP_REGULAR_DESCR", 
    "FOURFREESHEETSOBTAINEDPOPUP_REGULAR_PAWNEDDESCR", 
    "FREESHEETOBTAINEDPOPUP_PM2_DESCRLEFT", 
    "FREESHEETOBTAINEDPOPUP_PM2_DESCRRIGHT", 
    "FREESHEETOBTAINEDPOPUP_PM2_TITLE", 
    "FREESHEETOBTAINEDPOPUP_PM2_TITLELEFT", 
    "FREESHEETOBTAINEDPOPUP_PM2_TITLERIGHT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_DESCRLEFT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_DESCRRIGHT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_TITLE", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_TITLELEFT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_TITLERIGHT", 
    "FREESHEETPOPOVER_FREESHEETSINFO_DESCR", 
    "FREESHEETPOPOVER_FREESHEETSINFO_TITLE", 
    "FREESHEETPOPOVER_PAWNEDSHEETSINFO_DESCR", 
    "FREESHEETPOPOVER_PAWNEDSHEETSINFO_DESCR_NOONE", 
    "FREESHEETPOPOVER_PAWNEDSHEETSINFO_TITLE", 
    "FREESHEETPOPOVER_TITLE", 
    "HEADER_BACKBTN_DESCRLABEL_CAMPAIGN", 
    "HEADER_BACKBTN_DESCRLABEL_HANGAR", 
    "HEADER_BACKBTN_DESCRLABEL_OPERATION", 
    "HEADER_BACKBTN_LABEL", 
    "NAVIGATION_BACKBUTTON_ASSEMBLING", 
    "NAVIGATION_BACKBUTTON_CAMPAIGNSELECTOR", 
    "NAVIGATION_BACKBUTTON_DASHBOARD", 
    "NAVIGATION_BACKBUTTON_MISSIONS", 
    "NAVIGATION_BACKBUTTON_REWARDS", 
    "OPERATIONINFO_AWARDSBUTTON_LABEL", 
    "OPERATIONINFO_CHAINVEHREQ", 
    "OPERATIONINFO_LABEL", 
    "OPERATIONINFO_OPERATIONBTN_POSTPONED_DAYS", 
    "OPERATIONINFO_OPERATIONBTN_POSTPONED_LESSTHANDAY", 
    "OPERATIONINFO_TITLE", 
    "OPERATIONS_COMPLETED_DESC", 
    "OPERATIONS_CURRENT_DESC", 
    "OPERATIONS_FULLYCOMPLETED_DESC", 
    "OPERATIONS_LOCKED_DESC", 
    "OPERATIONS_TITLE1", 
    "OPERATIONS_TITLE10", 
    "OPERATIONS_TITLE11", 
    "OPERATIONS_TITLE2", 
    "OPERATIONS_TITLE3", 
    "OPERATIONS_TITLE4", 
    "OPERATIONS_TITLE5", 
    "OPERATIONS_TITLE6", 
    "OPERATIONS_TITLE7", 
    "OPERATIONS_TITLE8", 
    "OPERATIONS_TITLE9", 
    "OPERATIONS_UNLOCKED_DESC", 
    "OPERATIONTITLE_LABEL_DONE", 
    "OPERATIONTITLE_LABEL_EXCELLENTDONE", 
    "OPERATIONTITLE_LABEL_INPROGRESS_PM2", 
    "OPERATIONTITLE_LABEL_INPROGRESS_REGULAR", 
    "OPERATIONTITLE_LABEL_LOCKED", 
    "OPERATIONTITLE_LABEL_NOTSTARTED", 
    "OPERATIONTITLE_LABEL_NOTSTARTEDNOVEHICLE", 
    "OPERATIONTITLE_LABEL_NOVEHICLE_PM2", 
    "OPERATIONTITLE_LABEL_NOVEHICLE_REGULAR", 
    "OPERATIONTITLE_LABEL_TOMASTER", 
    "OPERATIONTITLE_LABEL_UNLOCKED_PM2", 
    "OPERATIONTITLE_LABEL_UNLOCKED_REGULAR", 
    "OPERATIONTITLE_TITLE", 
    "OPERATIONUNLOCKEDWINDOW_AWARDTEXT", 
    "OPERATIONUNLOCKEDWINDOW_DESCR", 
    "OPERATIONUNLOCKEDWINDOW_HEADER", 
    "OPERATIONUNLOCKEDWINDOW_NEXTBUTTON", 
    "OPERATIONUNLOCKEDWINDOW_TITLE", 
    "PAGES_BUTTON_INFOPAGE_DESCRIPTION", 
    "PAGES_BUTTON_VIDEO_DESCRIPTION", 
    "PERSONALMISSIONAWARDVIEW_AWARD_FREESHEET", 
    "PERSONALMISSIONAWARDVIEW_BOTTOMTABS_AWARDS_ADDITIONALAWARDS", 
    "PERSONALMISSIONAWARDVIEW_BOTTOMTABS_AWARDS_MAINAWARDS", 
    "PERSONALMISSIONAWARDVIEW_SUBTITLE", 
    "PERSONALMISSIONAWARDVIEW_TITLE", 
    "PERSONALMISSIONAWARDVIEW_TITLE_ONE", 
    "PERSONALMISSIONAWARDVIEW_TITLE_PERFECT", 
    "PERSONALMISSIONFIRSTENTRYVIEW_ACKNOWLEDGEBTN", 
    "PERSONALMISSIONFIRSTENTRYVIEW_DETAILEDDESCRIPTION_BTNBACK", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTCHASSIS", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTENGINE", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTGUN", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTHULL", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTHULLANDTURRET", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_CHASSIS", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_ENGINE", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_GUN", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_HULL", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_HULLANDTURRET", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_RADIO", 
    "PERSONALMISSIONS_TANKGIRLSPOPOVER_RECRUITBTN", 
    "PERSONALMISSIONS_TANKGIRLSPOPOVER_TITLE", 
    "PERSONALMISSIONS_VIDEO_TITLE",

### gui.server_events.event_items.PERSONAL_MISSIONS.chainNameByVehicleType

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PERSONAL_MISSIONS"
}

### gui.server_events.event_items.PERSONAL_MISSIONS.getAllianceChainTooltipDescr

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PERSONAL_MISSIONS"
}

### gui.server_events.event_items.PERSONAL_MISSIONS.getAllianceDetails

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PERSONAL_MISSIONS"
}

### gui.server_events.event_items.PERSONAL_MISSIONS.getAllianceName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PERSONAL_MISSIONS"
}

### gui.server_events.event_items.PERSONAL_MISSIONS.getMultiplierDescr

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PERSONAL_MISSIONS"
}

### gui.server_events.event_items.PERSONAL_MISSIONS.sheetNoVehicleWarning

- Kind: method
- Signature: (cls, mpType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PERSONAL_MISSIONS"
}

### gui.server_events.event_items.PERSONAL_MISSIONS_30

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 273, 
  "attribute_names": [
    "CAMPAIGNSELECTOR_COMPLETEDALL_SUBTITLE", 
    "CAMPAIGNSELECTOR_COMPLETEDALL_TITLE", 
    "CAMPAIGNSELECTOR_LOCKED", 
    "CAMPAIGNSELECTOR_OPERATION_TOOLTIP_LOCKED", 
    "CAMPAIGNSELECTOR_STATUS_BUTTON_ACTIVATE", 
    "CAMPAIGNSELECTOR_STATUS_BUTTON_SWITCHCAMPAIGN", 
    "CAMPAIGNSELECTOR_STATUS_BUTTON_SWITCHCAMPAIGNS", 
    "CAMPAIGNSELECTOR_STATUS_BUTTON_TOOLTIP", 
    "CAMPAIGNSELECTOR_STATUS_COMPLETED_FIRSTTWO", 
    "CAMPAIGNSELECTOR_STATUS_COMPLETED_THIRD", 
    "CAMPAIGNSELECTOR_STATUS_TEXT_ACTIVATE", 
    "CAMPAIGNSELECTOR_STATUS_TEXT_SWITCHCAMPAIGN", 
    "CAMPAIGNSELECTOR_STATUS_TEXT_SWITCHCAMPAIGNS", 
    "CAMPAIGNSELECTOR_STATUS_TOOLTIP_FIRSTTWO", 
    "CAMPAIGNSELECTOR_STATUS_TOOLTIP_THIRD", 
    "CAMPAIGNSELECTOR_STATUS_TOOLTIP_TITLE", 
    "COMMON_CATEGORY_ASSAULT", 
    "COMMON_CATEGORY_SNIPER", 
    "COMMON_CATEGORY_SUPPORT", 
    "COMMON_ROLE_ASSAULT", 
    "COMMON_ROLE_BREAKTHROUGH", 
    "COMMON_ROLE_SNIPER", 
    "COMMON_ROLE_SUPPORT", 
    "COMMON_ROLE_UNIVERSAL", 
    "CONDITIONS_REQUIREDVEHICLE_BOTTOMLABEL", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_1", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_10", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_11", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_12", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_13", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_14", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_15", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_2", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_3", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_4", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_5", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_6", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_7", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_8", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_9", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_1", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_10", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_11", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_12", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_13", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_14", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_15", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_2", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_3", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_4", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_5", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_6", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_7", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_8", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_9", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_1", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_10", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_11", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_12", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_13", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_14", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_15", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_2", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_3", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_4", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_5", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_6", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_7", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_8", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_9", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_1", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_10", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_11", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_12", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_13", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_14", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_15", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_2", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_3", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_4", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_5", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_6", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_7", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_8", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_9", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_1", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_10", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_11", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_12", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_13", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_14", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_15", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_2", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_3", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_4", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_5", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_6", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_7", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_8", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_9", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_1", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_10", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_11", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_12", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_13", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_14", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_15", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_2", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_3", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_4", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_5", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_6", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_7", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_8", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_9", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_1", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_10", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_11", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_12", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_13", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_14", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_15", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_2", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_3", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_4", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_5", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_6", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_7", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_8", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_9", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_1", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_10", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_11", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_12", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_13", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_14", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_15", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_2", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_3", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_4", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_5", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_6", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_7", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_8", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_9", 
    "MAIN_ADDITIONALMISSION_TEXT_COMPLETED", 
    "MAIN_ADDITIONALMISSION_TEXT_DAILY", 
    "MAIN_ADDITIONALMISSION_TEXT_WEEKLY", 
    "MAIN_ADDITIONALMISSION_TITLE_DAILY", 
    "MAIN_ADDITIONALMISSION_TITLE_WEEKLY", 
    "MAIN_ASSEMBLING_COMPONENT", 
    "MAIN_BANNER_TITLE", 
    "MAIN_CHAIN_ALL_NAME_ENUM", 
    "MAIN_CHAIN_ASSAULT_NAME", 
    "MAIN_CHAIN_SNIPER_NAME", 
    "MAIN_CHAIN_SUPPORT_NAME", 
    "MAIN_COMPLETE_BUTTON", 
    "MAIN_COMPLETE_DESCRIPTION_CAMPAIGNFINISHED", 
    "MAIN_COMPLETE_DESCRIPTION_NOTALLCOMPLETED", 
    "MAIN_COMPLETE_DESCRIPTION_NOTALLCOMPLETEDWITHHONOR", 
    "MAIN_COMPLETE_TITLE", 
    "MAIN_MENUITEM_STATE_ACTIVE", 
    "MAIN_MENUITEM_STATE_AVAILABLE", 
    "MAIN_MENUITEM_STATE_COMPLETED", 
    "MAIN_MENUITEM_STATE_COMPLETEDWITHHONORS", 
    "MAIN_MENUITEM_STATE_UNAVAILABLE", 
    "MAIN_MENUITEM_TOOLTIP_VIDEOINTRO", 
    "MAIN_MISSIONS_BUTTON_TOOLTIP_TOACTIVEMISSION", 
    "MAIN_MISSIONS_CARD_TOOLTIP_DONE", 
    "MAIN_MISSIONS_CARD_TOOLTIP_LOCKED", 
    "MAIN_MISSIONS_CATEGORY_DESCRIPTION", 
    "MAIN_MISSIONS_CATEGORY_VEHICLES_ASSAULT", 
    "MAIN_MISSIONS_CATEGORY_VEHICLES_SNIPER", 
    "MAIN_MISSIONS_CATEGORY_VEHICLES_SUPPORT", 
    "MAIN_MISSION_COUNTER", 
    "MAIN_MISSION_MISSION_QUEST_SEPARATOR", 
    "MAIN_MISSION_SUBTITLE", 
    "MAIN_MISSION_TEXT_ALERT", 
    "MAIN_MISSION_TEXT_COMPLETED", 
    "MAIN_OPERATION_BUTTON_A

### gui.server_events.event_items.PERSONAL_MISSIONS_30.chainNameByRole

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PERSONAL_MISSIONS_30"
}

### gui.server_events.event_items.PMCampaign

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_PMCampaign__branch", 
    "_PMCampaign__campaignFinishedQuest", 
    "_PMCampaign__id", 
    "_PMCampaign__info", 
    "_PMCampaign__isFullCompleted", 
    "_PMCampaign__isStarted", 
    "_PMCampaign__isUnlocked", 
    "_PMCampaign__operations", 
    "addOperation", 
    "getCampaignFinishedQuest", 
    "getID", 
    "getName", 
    "getOperations", 
    "getUserDescription", 
    "getUserName", 
    "isFullCompleted", 
    "isStarted", 
    "isUnlocked", 
    "updateProgress"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.event_items.PMCampaign.addOperation

- Kind: method
- Signature: (self, operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMCampaign"
}

### gui.server_events.event_items.PMCampaign.getCampaignFinishedQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMCampaign"
}

### gui.server_events.event_items.PMCampaign.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMCampaign"
}

### gui.server_events.event_items.PMCampaign.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMCampaign"
}

### gui.server_events.event_items.PMCampaign.getOperations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMCampaign"
}

### gui.server_events.event_items.PMCampaign.getUserDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMCampaign"
}

### gui.server_events.event_items.PMCampaign.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMCampaign"
}

### gui.server_events.event_items.PMCampaign.isFullCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMCampaign"
}

### gui.server_events.event_items.PMCampaign.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMCampaign"
}

### gui.server_events.event_items.PMCampaign.isUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMCampaign"
}

### gui.server_events.event_items.PMCampaign.updateProgress

- Kind: method
- Signature: (self, hiddenQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMCampaign"
}

### gui.server_events.event_items.PMOperation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 99, 
  "attribute_names": [
    "_PMOperation__achievements", 
    "_PMOperation__bonuses", 
    "_PMOperation__branch", 
    "_PMOperation__disabled", 
    "_PMOperation__finalQuests", 
    "_PMOperation__freeTokensCount", 
    "_PMOperation__freeTokensTotalCount", 
    "_PMOperation__getOperationMissionCategoryIconPath", 
    "_PMOperation__getVehDetailsFromTokens", 
    "_PMOperation__hasRequiredVehicles", 
    "_PMOperation__id", 
    "_PMOperation__info", 
    "_PMOperation__initialQuests", 
    "_PMOperation__isAwardAchieved", 
    "_PMOperation__isPaused", 
    "_PMOperation__isUnlocked", 
    "_PMOperation__isWithAwardListBranch", 
    "_PMOperation__isWithoutAwardListBranch", 
    "_PMOperation__pmPointsMaxCount", 
    "_PMOperation__pmPointsTotalCount", 
    "_PMOperation__quests", 
    "_PMOperation__requiredLevel", 
    "_PMOperation__rewardHonorQuest", 
    "_PMOperation__rewardQuest", 
    "_PMOperation__tokens", 
    "_PMOperation__vehDetails", 
    "addQuest", 
    "getAchievements", 
    "getAllianceID", 
    "getAwardListRewardHonorQuest", 
    "getBonuses", 
    "getBranch", 
    "getBranchName", 
    "getCampaignID", 
    "getChainByClassifierAttr", 
    "getChainClassifier", 
    "getChainDescription", 
    "getChainIcon", 
    "getChainMajorTag", 
    "getChainName", 
    "getChainSize", 
    "getChainSortKey", 
    "getChainTotalTokensCount", 
    "getChainsCount", 
    "getCompletedFinalQuests", 
    "getCompletedQuests", 
    "getFinalQuests", 
    "getFreeTokensCount", 
    "getFreeTokensTotalCount", 
    "getFullCompletedQuests", 
    "getID", 
    "getIconID", 
    "getInProgressQuests", 
    "getInitialQuests", 
    "getIterationChain", 
    "getMaxPmPointsCount", 
    "getName", 
    "getNextOperationIDs", 
    "getPMAwardListVehicleBonus", 
    "getPawnedQuests", 
    "getPrice", 
    "getQuests", 
    "getQuestsByFilter", 
    "getQuestsCount", 
    "getQuestsInChainByFilter", 
    "getRequiredVehicleLevel", 
    "getRewardQuest", 
    "getShortUserName", 
    "getSmallChainIcon", 
    "getTokens", 
    "getTokensCount", 
    "getTokensPawnedCount", 
    "getTotalPmPointsCount", 
    "getTotalTokensCount", 
    "getUserDescription", 
    "getUserName", 
    "getVehDetails", 
    "getVehicleBonus", 
    "hasCollectedAllPoints", 
    "hasRequiredVehicles", 
    "isActive", 
    "isAvailable", 
    "isAwardAchieved", 
    "isCompleted", 
    "isDisabled", 
    "isFullCompleted", 
    "isInProgress", 
    "isPaused", 
    "isStarted", 
    "isUnlocked", 
    "isWithAwardListBranch", 
    "isWithoutAwardListBranch", 
    "setDisabledState", 
    "setRequiredVehicleLevel", 
    "updateProgress"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.event_items.PMOperation._PMOperation__getOperationMissionCategoryIconPath

- Kind: method
- Signature: (size, classifier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation._PMOperation__getVehDetailsFromTokens

- Kind: method
- Signature: (self, hiddenQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.addQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getAllianceID

- Kind: method
- Signature: (self, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getAwardListRewardHonorQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getBranch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getBranchName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getCampaignID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getChainByClassifierAttr

- Kind: method
- Signature: (self, classifier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getChainClassifier

- Kind: method
- Signature: (self, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getChainDescription

- Kind: method
- Signature: (self, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getChainIcon

- Kind: method
- Signature: (self, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getChainMajorTag

- Kind: method
- Signature: (self, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getChainName

- Kind: method
- Signature: (self, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getChainSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getChainSortKey

- Kind: method
- Signature: (self, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getChainTotalTokensCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getChainsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getCompletedFinalQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getCompletedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getFinalQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getFreeTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getFreeTokensTotalCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getFullCompletedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getIconID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getInProgressQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getInitialQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getIterationChain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getMaxPmPointsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getNextOperationIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getPMAwardListVehicleBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getPawnedQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getQuestsByFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getQuestsInChainByFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getRequiredVehicleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getRewardQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getShortUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getSmallChainIcon

- Kind: method
- Signature: (self, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getTokensPawnedCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getTotalPmPointsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getTotalTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getUserDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getVehDetails

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.getVehicleBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.hasCollectedAllPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.hasRequiredVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.isAwardAchieved

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.isCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.isFullCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.isInProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.isUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.isWithAwardListBranch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.isWithoutAwardListBranch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.setDisabledState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.setRequiredVehicleLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PMOperation.updateProgress

- Kind: method
- Signature: (self, qp, hiddenQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

### gui.server_events.event_items.PM_BRANCH

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

### gui.server_events.event_items.PM_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_FLAG"
  ]
}

### gui.server_events.event_items.PersonalMission

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 85, 
  "attribute_names": [
    "ONE_BATTLE_OPERATIONS_IDS", 
    "_PersonalMission__campaignID", 
    "_PersonalMission__canBePawned", 
    "_PersonalMission__checkForFlags", 
    "_PersonalMission__checkForStates", 
    "_PersonalMission__conditionsConfig", 
    "_PersonalMission__conditionsProgress", 
    "_PersonalMission__disabled", 
    "_PersonalMission__hasRequiredVehicles", 
    "_PersonalMission__missionConditionState", 
    "_PersonalMission__pmType", 
    "_PersonalMission__pqProgress", 
    "_TankmanBonus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_data", 
    "_groupID", 
    "_id", 
    "areTokensPawned", 
    "canBePawned", 
    "canBeSelected", 
    "clearConditionState", 
    "getAddQuestID", 
    "getBonuses", 
    "getCampaignID", 
    "getChainID", 
    "getConditionsConfig", 
    "getConditionsProgress", 
    "getDummyHeaderType", 
    "getGeneralQuestID", 
    "getInternalID", 
    "getMainQuestID", 
    "getMajorTag", 
    "getOperationID", 
    "getPMType", 
    "getPawnCost", 
    "getQuestBranch", 
    "getQuestBranchName", 
    "getQuestClassifier", 
    "getShortUserName", 
    "getTankmanBonus", 
    "getUserAdvice", 
    "getUserDescription", 
    "getUserName", 
    "getUserType", 
    "getVehMaxLevel", 
    "getVehMinLevel", 
    "hasAdditionalConditions", 
    "hasCompletedAllMissionConditions", 
    "hasCompletedUniqueBattleConditions", 
    "hasProgress", 
    "hasRequiredVehicles", 
    "isAmongUsedQuestVehicle", 
    "isAvailable", 
    "isAvailableToPerform", 
    "isCompleted", 
    "isDisabled", 
    "isDone", 
    "isFinal", 
    "isFullCompleted", 
    "isInProgress", 
    "isInitial", 
    "isMainCompleted", 
    "isOnPause", 
    "isOneBattleQuest", 
    "isUnlocked", 
    "needToGetAddReward", 
    "needToGetAllReward", 
    "needToGetMainReward", 
    "needToGetReward", 
    "needToGetTankWoman", 
    "setCanBePawned", 
    "setDisabledState", 
    "setMissionConditionState", 
    "setRequiredVehiclesPresence", 
    "updatePqStateInBattle", 
    "updateProgress"
  ], 
  "bases": [
    "gui.server_events.event_items.ServerEventAbstract"
  ]
}

### gui.server_events.event_items.PersonalMission._PersonalMission__checkForFlags

- Kind: method
- Signature: (self, flagsToCheck)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission._PersonalMission__checkForStates

- Kind: method
- Signature: (self, *statesToCheck)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.areTokensPawned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.canBePawned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.canBeSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.clearConditionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.getAddQuestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.getBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.getCampaignID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.getChainID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.getConditionsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.getConditionsProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.getDummyHeaderType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.getGeneralQuestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.getInternalID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.getMainQuestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.getMajorTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.getOperationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.getPMType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.getPawnCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.getQuestBranch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.getQuestBranchName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.getQuestClassifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.getShortUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.getTankmanBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.getUserAdvice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.getUserDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.getUserType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.getVehMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.getVehMinLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.hasAdditionalConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.hasCompletedAllMissionConditions

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.hasCompletedUniqueBattleConditions

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.hasProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.hasRequiredVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.isAmongUsedQuestVehicle

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.isAvailableToPerform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.isCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.isDone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.isFinal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.isFullCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.isInProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.isInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.isMainCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.isOnPause

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.isOneBattleQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.isUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.needToGetAddReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.needToGetAllReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.needToGetMainReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.needToGetReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.needToGetTankWoman

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.setCanBePawned

- Kind: method
- Signature: (self, canBePawned)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.setDisabledState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.setMissionConditionState

- Kind: method
- Signature: (self, vehID, progressID, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.setRequiredVehiclesPresence

- Kind: method
- Signature: (self, hasRequiredVehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.updatePqStateInBattle

- Kind: method
- Signature: (self, pqState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMission.updateProgress

- Kind: method
- Signature: (self, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMission"
}

### gui.server_events.event_items.PersonalMissionsProgressRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "PersonalMissionProgress", 
    "_DefaultLastWomanIDs", 
    "_PersonalMissionsProgressRequester__getQuestsData", 
    "_PersonalMissionsProgressRequester__getReqularProgress", 
    "clear", 
    "getActiveCampaigns", 
    "getConditionsProgressByID", 
    "getPersonalMissionProgress", 
    "getPersonalMissionsFreeSlots", 
    "getSelectedPersonalMissionsIDs", 
    "getTankmanLastIDs", 
    "isCampaignActive", 
    "request"
  ], 
  "bases": [
    "gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester"
  ]
}

### gui.server_events.event_items.PersonalMissionsProgressRequester._PersonalMissionsProgressRequester__getQuestsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMissionsProgressRequester"
}

### gui.server_events.event_items.PersonalMissionsProgressRequester._PersonalMissionsProgressRequester__getReqularProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMissionsProgressRequester"
}

### gui.server_events.event_items.PersonalMissionsProgressRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMissionsProgressRequester"
}

### gui.server_events.event_items.PersonalMissionsProgressRequester.getActiveCampaigns

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMissionsProgressRequester"
}

### gui.server_events.event_items.PersonalMissionsProgressRequester.getConditionsProgressByID

- Kind: method
- Signature: (self, conditionsProgressID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMissionsProgressRequester"
}

### gui.server_events.event_items.PersonalMissionsProgressRequester.getPersonalMissionProgress

- Kind: method
- Signature: (self, pqType, personalMissionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMissionsProgressRequester"
}

### gui.server_events.event_items.PersonalMissionsProgressRequester.getPersonalMissionsFreeSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMissionsProgressRequester"
}

### gui.server_events.event_items.PersonalMissionsProgressRequester.getSelectedPersonalMissionsIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMissionsProgressRequester"
}

### gui.server_events.event_items.PersonalMissionsProgressRequester.getTankmanLastIDs

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMissionsProgressRequester"
}

### gui.server_events.event_items.PersonalMissionsProgressRequester.isCampaignActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMissionsProgressRequester"
}

### gui.server_events.event_items.PersonalMissionsProgressRequester.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalMissionsProgressRequester"
}

### gui.server_events.event_items.PersonalQuest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_PersonalQuest__linkedActions", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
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
    "expiryTime", 
    "getFinishTime", 
    "getFinishTimeRawInUTC", 
    "getRequiredToken", 
    "postBattleCond", 
    "preBattleCond", 
    "vehicleReqs"
  ], 
  "bases": [
    "gui.server_events.event_items.Quest"
  ]
}

### gui.server_events.event_items.PersonalQuest.getFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalQuest"
}

### gui.server_events.event_items.PersonalQuest.getFinishTimeRawInUTC

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalQuest"
}

### gui.server_events.event_items.PersonalQuest.getRequiredToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalQuest"
}

### gui.server_events.event_items.PersonalQuestBuilder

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

### gui.server_events.event_items.PersonalQuestBuilder.buildQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalQuestBuilder"
}

### gui.server_events.event_items.PersonalQuestBuilder.isSuitableQuest

- Kind: method
- Signature: (cls, questType, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PersonalQuestBuilder"
}

### gui.server_events.event_items.PostBattleConditions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_handleCondition"
  ], 
  "bases": [
    "gui.server_events.parsers.ConditionsParser"
  ]
}

### gui.server_events.event_items.PostBattleConditions._handleCondition

- Kind: method
- Signature: (self, name, data, uniqueName, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PostBattleConditions"
}

### gui.server_events.event_items.PreBattleConditions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_handleCondition"
  ], 
  "bases": [
    "gui.server_events.parsers.ConditionsParser"
  ]
}

### gui.server_events.event_items.PreBattleConditions._handleCondition

- Kind: method
- Signature: (self, name, data, uniqueName, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PreBattleConditions"
}

### gui.server_events.event_items.PremiumQuest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getUserName"
  ], 
  "bases": [
    "gui.server_events.event_items.Quest"
  ]
}

### gui.server_events.event_items.PremiumQuest.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PremiumQuest"
}

### gui.server_events.event_items.PremiumQuestBuilder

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

### gui.server_events.event_items.PremiumQuestBuilder.buildQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PremiumQuestBuilder"
}

### gui.server_events.event_items.PremiumQuestBuilder.isSuitableQuest

- Kind: method
- Signature: (cls, questType, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.PremiumQuestBuilder"
}

### gui.server_events.event_items.QUESTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1730, 
  "attribute_names": [
    "ACTION_AUTO_BERTHSPRICES", 
    "ACTION_AUTO_CALENDAR", 
    "ACTION_AUTO_CHANGEROLECOST", 
    "ACTION_AUTO_CLANCREATIONCOST", 
    "ACTION_AUTO_CREDITSDROPSKILLSCOST", 
    "ACTION_AUTO_CREDITSTANKMANCOST", 
    "ACTION_AUTO_DROPSKILLS_MIXED", 
    "ACTION_AUTO_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_MIXED", 
    "ACTION_AUTO_EXCHANGERATE", 
    "ACTION_AUTO_FEMALEPASSPORTCHANGECOST", 
    "ACTION_AUTO_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_AUTO_FREEXPTOTMANXPRATE", 
    "ACTION_AUTO_GOLDDROPSKILLSCOST", 
    "ACTION_AUTO_GOLDTANKMANCOST", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICE", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICEALL", 
    "ACTION_AUTO_MUL_GOODIEPRICE", 
    "ACTION_AUTO_MUL_GOODIEPRICEALL", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICE", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_AUTO_MUL_SHELLPRICE", 
    "ACTION_AUTO_MUL_SHELLPRICEALL", 
    "ACTION_AUTO_PAIDREMOVALCOST", 
    "ACTION_AUTO_PASSPORTCHANGECOST", 
    "ACTION_AUTO_PREMIUMPACKET14COST", 
    "ACTION_AUTO_PREMIUMPACKET180COST", 
    "ACTION_AUTO_PREMIUMPACKET1COST", 
    "ACTION_AUTO_PREMIUMPACKET30COST", 
    "ACTION_AUTO_PREMIUMPACKET360COST", 
    "ACTION_AUTO_PREMIUMPACKET3COST", 
    "ACTION_AUTO_PREMIUMPACKET7COST", 
    "ACTION_AUTO_PREMIUMPACKET90COST", 
    "ACTION_AUTO_SET_EQUIPMENTPRICE", 
    "ACTION_AUTO_SET_GOODIEPRICE", 
    "ACTION_AUTO_SET_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_SET_PRICEGROUPPRICE", 
    "ACTION_AUTO_SET_SHELLPRICE", 
    "ACTION_AUTO_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_MIXED", 
    "ACTION_AUTO_SLOTSPRICES", 
    "ACTION_AUTO_TANKMEN_MIXED", 
    "ACTION_AUTO_TRADEINSELLPRICEFACTOR", 
    "ACTION_AUTO_VEHICLEBUYPRICE", 
    "ACTION_AUTO_VEHICLERENTPRICE", 
    "ACTION_AUTO_WINXPFACTORMODE_ALWAYS", 
    "ACTION_AUTO_WINXPFACTORMODE_DAILY", 
    "ACTION_BOOSTER_BOOSTER_CREDITS", 
    "ACTION_BOOSTER_BOOSTER_CREW_XP", 
    "ACTION_BOOSTER_BOOSTER_FREE_XP", 
    "ACTION_BOOSTER_BOOSTER_REPAIR", 
    "ACTION_BOOSTER_BOOSTER_XP", 
    "ACTION_BUTTON_BERTHSPRICES", 
    "ACTION_BUTTON_CALENDAR", 
    "ACTION_BUTTON_CHANGEROLECOST", 
    "ACTION_BUTTON_CLANCREATIONCOST", 
    "ACTION_BUTTON_CREDITSDROPSKILLSCOST", 
    "ACTION_BUTTON_CREDITSTANKMANCOST", 
    "ACTION_BUTTON_DROPSKILLS_MIXED", 
    "ACTION_BUTTON_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_MIXED", 
    "ACTION_BUTTON_EXCHANGERATE", 
    "ACTION_BUTTON_FEMALEPASSPORTCHANGECOST", 
    "ACTION_BUTTON_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_BUTTON_FREEXPTOTMANXPRATE", 
    "ACTION_BUTTON_GOLDDROPSKILLSCOST", 
    "ACTION_BUTTON_GOLDTANKMANCOST", 
    "ACTION_BUTTON_MUL_EQUIPMENTPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICEALL", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICE", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_BUTTON_MUL_SHELLPRICE", 
    "ACTION_BUTTON_PAIDREMOVALCOST", 
    "ACTION_BUTTON_PASSPORTCHANGECOST", 
    "ACTION_BUTTON_PREMIUMPACKET_CONTINUE", 
    "ACTION_BUTTON_PREMIUMPACKET_NEW", 
    "ACTION_BUTTON_SET_EQUIPMENTPRICE", 
    "ACTION_BUTTON_SET_GOODIEPRICE", 
    "ACTION_BUTTON_SET_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_SET_PRICEGROUPPRICE", 
    "ACTION_BUTTON_SET_SHELLPRICE", 
    "ACTION_BUTTON_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_MIXED", 
    "ACTION_BUTTON_SLOTSPRICES", 
    "ACTION_BUTTON_TANKMEN_MIXED", 
    "ACTION_BUTTON_TRADEINSELLPRICEFACTOR", 
    "ACTION_BUTTON_VEHICLEBUYPRICE", 
    "ACTION_BUTTON_VEHICLERENTPRICE", 
    "ACTION_BUTTON_WINXPFACTORMODE_ALWAYS", 
    "ACTION_BUTTON_WINXPFACTORMODE_DAILY", 
    "ACTION_CHAIN_HINT_CAMOUFLAGES", 
    "ACTION_CHAIN_HINT_CHANGEDOCUMENTS", 
    "ACTION_CHAIN_HINT_CHANGEROLEDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETRAINING", 
    "ACTION_CHAIN_HINT_CUSTOMIZATION", 
    "ACTION_CHAIN_HINT_DROPSKILLS", 
    "ACTION_CHAIN_HINT_EMBLEMS", 
    "ACTION_CHAIN_HINT_INSCRIPTIONS", 
    "ACTION_CHAIN_HINT_OPENCREWBOOKS", 
    "ACTION_CHAIN_HINT_OPENPERSONALCASE", 
    "ACTION_CHAIN_HINT_PREMDAYS", 
    "ACTION_CHAIN_HINT_REMOVALCOST", 
    "ACTION_CHAIN_HINT_RETRAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_SHELLSPRICE", 
    "ACTION_CHAIN_HINT_WINXPFACTORMODE", 
    "ACTION_COMINGSOON_LABEL", 
    "ACTION_COMINGSOON_TIME", 
    "ACTION_DISCOUNT_DISCOUNTTEXT", 
    "ACTION_DISCOUNT_DISCOUNTUPTOTEXT", 
    "ACTION_DISCOUNT_MODIFIER", 
    "ACTION_DISCOUNT_MORE", 
    "ACTION_DISCOUNT_PERCENT", 
    "ACTION_DISCOUNT_TRADEINLABELTEXT", 
    "ACTION_DISCOUNT_XP", 
    "ACTION_EMPTY_BTNLABEL", 
    "ACTION_EMPTY_INFO", 
    "ACTION_ENUM", 
    "ACTION_EXCHANGERATE_GOLD2CREDIT", 
    "ACTION_FULL_BERTHSPRICES", 
    "ACTION_FULL_CALENDAR", 
    "ACTION_FULL_CHANGEROLECOST", 
    "ACTION_FULL_CLANCREATIONCOST", 
    "ACTION_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_FULL_CREDITSTANKMANCOST", 
    "ACTION_FULL_DROPSKILLS_MIXED", 
    "ACTION_FULL_EXCHANGERATE", 
    "ACTION_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_FULL_GOLDTANKMANCOST", 
    "ACTION_FULL_MUL_SHELLPRICE", 
    "ACTION_FULL_PAIDREMOVALCOST", 
    "ACTION_FULL_PASSPORTCHANGECOST", 
    "ACTION_FULL_PREMIUMPACKET14COST", 
    "ACTION_FULL_PREMIUMPACKET180COST", 
    "ACTION_FULL_PREMIUMPACKET1COST", 
    "ACTION_FULL_PREMIUMPACKET30COST", 
    "ACTION_FULL_PREMIUMPACKET360COST", 
    "ACTION_FULL_PREMIUMPACKET3COST", 
    "ACTION_FULL_PREMIUMPACKET7COST", 
    "ACTION_FULL_PREMIUMPACKET90COST", 
    "ACTION_FULL_SET_SHELLPRICE", 
    "ACTION_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_MIXED", 
    "ACTION_FULL_SLOTSPRICES", 
    "ACTION_FULL_TANKMEN_MIXED", 
    "ACTION_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_FULL_VEHICLEBUYPRICE", 
    "ACTION_FULL_VEHICLERENTPRICE", 
    "ACTION_FULL_WINXPFACTORMODE_ALWAYS", 
    "ACTION_FULL_WINXPFACTORMODE_DAILY", 
    "ACTION_HERO_FULL_BERTHSPRICES", 
    "ACTION_HERO_FULL_CALENDAR", 
    "ACTION_HERO_FULL_CHANGEROLECOST", 
    "ACTION_HERO_FULL_CLANCREATIONCOST", 
    "ACTION_HERO_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_HERO_FULL_DROPSKILLS_MIXED", 
    "ACTION_HERO_FULL_EXCHANGERATE", 
    "ACTION_HERO_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_HERO_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_HERO_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_HERO_FULL_MUL_SHELLPRICE", 
    "ACTION_HERO_FULL_PAIDREMOVALCOST", 
    "ACTION_HERO_FULL_PASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_PREMIUMPACKET14COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET180COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET1COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET30COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET360COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET3COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET7COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET90COST", 
    "ACTION_HERO_FULL_SET_SHELLPRICE", 
    "ACTION_HERO_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_MIXED", 
    "ACTION_HERO_FULL_SLOTSPRICES", 
    "ACTION_HERO_FULL_TANKMEN_MIXED", 
    "ACTION_HERO_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_LABEL_BATTLEQUESTS", 
    "ACTION_MORE_TYPE_CUSTOMIZATIONS", 
    "ACTION_MORE_TYPE_EQUIPMENT", 
    "ACTION_MORE_TYPE_GOODIES", 
    "ACTION_MORE_TYPE_OPT

### gui.server_events.event_items.QUESTS.getActionDescription

- Kind: method
- Signature: (cls, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.QUESTS"
}

### gui.server_events.event_items.QUESTS.getAddBottomVehType

- Kind: method
- Signature: (cls, alliance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.QUESTS"
}

### gui.server_events.event_items.QUESTS.getBonusName

- Kind: method
- Signature: (cls, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.QUESTS"
}

### gui.server_events.event_items.QUESTS.getDetailsDossier

- Kind: method
- Signature: (cls, battleTypeName, keyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.QUESTS"
}

### gui.server_events.event_items.QUESTS.getTokenTitle

- Kind: method
- Signature: (cls, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.QUESTS"
}

### gui.server_events.event_items.QUEST_PROGRESS_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "COMPLETED", 
    "COMPLETED_STATES", 
    "FAILED", 
    "FINISHED_STATES", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "PRELIMINARY_COMPLETED", 
    "PRELIMINARY_FAILED"
  ], 
  "bases": []
}

### gui.server_events.event_items.Quest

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

### gui.server_events.event_items.Quest._Quest__checkGroupedCompletion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest._Quest__getVehicleStyleBonuses

- Kind: method
- Signature: (vehiclesData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest._bonusDecorator

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest._checkConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest._checkVehicleConditions

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest.getBonusCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest.getBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest.getChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest.getCompensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest.getConditionsDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest.getGroupType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest.getParents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest.getParentsName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest.getProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest.getProgressExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest.getRawBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest.getSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest.getUserType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest.hasBonusType

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest.hasPremIGRVehBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest.isCompensationPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest.isCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest.isCompletedByGroup

- Kind: method
- Signature: (self, groupByKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest.linkedActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest.postBattleInfo

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest.setChildren

- Kind: method
- Signature: (self, children)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest.setParents

- Kind: method
- Signature: (self, parents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest.setParentsName

- Kind: method
- Signature: (self, parentsName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest.shouldBeShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.Quest.showMissionAction

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.Quest"
}

### gui.server_events.event_items.RES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACH

### gui.server_events.event_items.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

### gui.server_events.event_items.RankedQuest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_RankedQuest__dictMaker", 
    "_RankedQuest__isQualificationQuest", 
    "_RankedQuest__linkedActions", 
    "_RankedQuest__parseRankSeasonData", 
    "_RankedQuest__qualificationBattlesCount", 
    "_RankedQuest__rankedData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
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
    "getCycleID", 
    "getQualificationBattlesCount", 
    "getRank", 
    "getSeasonID", 
    "isForRank", 
    "isProcessedAtCycleEnd", 
    "isQualificationQuest", 
    "postBattleCond", 
    "preBattleCond", 
    "vehicleReqs"
  ], 
  "bases": [
    "gui.server_events.event_items.Quest"
  ]
}

### gui.server_events.event_items.RankedQuest._RankedQuest__dictMaker

- Kind: method
- Signature: (cls, kVList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RankedQuest"
}

### gui.server_events.event_items.RankedQuest._RankedQuest__parseRankSeasonData

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RankedQuest"
}

### gui.server_events.event_items.RankedQuest.getCycleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RankedQuest"
}

### gui.server_events.event_items.RankedQuest.getQualificationBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RankedQuest"
}

### gui.server_events.event_items.RankedQuest.getRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RankedQuest"
}

### gui.server_events.event_items.RankedQuest.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RankedQuest"
}

### gui.server_events.event_items.RankedQuest.isForRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RankedQuest"
}

### gui.server_events.event_items.RankedQuest.isProcessedAtCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RankedQuest"
}

### gui.server_events.event_items.RankedQuest.isQualificationQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RankedQuest"
}

### gui.server_events.event_items.RankedQuestBuilder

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

### gui.server_events.event_items.RankedQuestBuilder.buildQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RankedQuestBuilder"
}

### gui.server_events.event_items.RankedQuestBuilder.isSuitableQuest

- Kind: method
- Signature: (cls, questType, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.RankedQuestBuilder"
}

### gui.server_events.event_items.ServerEventAbstract

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "_ServerEventAbstract__isForCurrentPeriphery", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_checkConditions", 
    "_checkVehicleConditions", 
    "_connectionMgr", 
    "_data", 
    "_getTokenSaleState", 
    "_groupID", 
    "_id", 
    "getActiveTimeIntervals", 
    "getBonuses", 
    "getData", 
    "getDescription", 
    "getFinishTime", 
    "getFinishTimeLeft", 
    "getFinishTimeRaw", 
    "getFinishTimeRawInUTC", 
    "getGroupID", 
    "getID", 
    "getIconID", 
    "getNearestActivityTimeLeft", 
    "getNotificationText", 
    "getParents", 
    "getParentsName", 
    "getPriority", 
    "getStartTime", 
    "getStartTimeLeft", 
    "getStartTimeRaw", 
    "getTimeFromStartTillNow", 
    "getType", 
    "getUserName", 
    "getUserType", 
    "getWeekDays", 
    "hasPremIGRVehBonus", 
    "isAvailable", 
    "isCompleted", 
    "isGuiDisabled", 
    "isHidden", 
    "isIGR", 
    "isOutOfDate", 
    "isRawAvailable", 
    "isShowedPostBattle", 
    "isStarted", 
    "isTokensOnSale", 
    "isTokensOnSaleDynamic", 
    "isValidVehicleCondition", 
    "setGroupID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.event_items.ServerEventAbstract._ServerEventAbstract__isForCurrentPeriphery

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract._checkConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract._checkVehicleConditions

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract._getTokenSaleState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.getActiveTimeIntervals

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.getBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.getFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.getFinishTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.getFinishTimeRaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.getFinishTimeRawInUTC

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.getGroupID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.getIconID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.getNearestActivityTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.getNotificationText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.getParents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.getParentsName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.getStartTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.getStartTimeRaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.getTimeFromStartTillNow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.getUserType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.getWeekDays

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.hasPremIGRVehBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.isCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.isGuiDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.isIGR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.isOutOfDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.isRawAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.isShowedPostBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.isTokensOnSale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.isTokensOnSaleDynamic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.isValidVehicleCondition

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.ServerEventAbstract.setGroupID

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ServerEventAbstract"
}

### gui.server_events.event_items.SimpleBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_SimpleBonus__getCommonAwardsVOs", 
    "_format", 
    "_getWrappedBonusList", 
    "carouselFormat", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getCompensationReason", 
    "getContext", 
    "getDescription", 
    "getIcon", 
    "getIconBySize", 
    "getIconLabel", 
    "getIconResource", 
    "getLightViewModelData", 
    "getList", 
    "getName", 
    "getTooltip", 
    "getTooltipData", 
    "getTooltipIcon", 
    "getValue", 
    "getWrappedEpicBonusList", 
    "getWrappedLootBoxesBonusList", 
    "hasIconFormat", 
    "isCompensation", 
    "isEqual", 
    "isShowInGUI", 
    "itemsCache", 
    "setValue", 
    "updateContext", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.event_items.SimpleBonus._SimpleBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus._format

- Kind: method
- Signature: (self, styleSubset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.carouselFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.getCompensationReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.getContext

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.getIconBySize

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.getIconResource

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.getLightViewModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.getTooltipData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.getWrappedEpicBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.getWrappedLootBoxesBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.isCompensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.isEqual

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.updateContext

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.SimpleBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.SimpleBonus"
}

### gui.server_events.event_items.TOKEN_SHOP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HIDE", 
    "SHOW", 
    "WEB"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.event_items.TokenQuest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_checkConditions"
  ], 
  "bases": [
    "gui.server_events.event_items.Quest"
  ]
}

### gui.server_events.event_items.TokenQuest._checkConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.TokenQuest"
}

### gui.server_events.event_items.TokenQuestAccountRequirements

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

### gui.server_events.event_items.TokenQuestAccountRequirements._handleCondition

- Kind: method
- Signature: (self, name, data, uniqueName, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.TokenQuestAccountRequirements"
}

### gui.server_events.event_items.TokenQuestBuilder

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

### gui.server_events.event_items.TokenQuestBuilder.buildQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.TokenQuestBuilder"
}

### gui.server_events.event_items.TokenQuestBuilder.isSuitableQuest

- Kind: method
- Signature: (cls, questType, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.TokenQuestBuilder"
}

### gui.server_events.event_items.ValidationResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ValidationResult(isValid, reason)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isValid", 
    "reason"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.server_events.event_items.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ValidationResult"
}

### gui.server_events.event_items.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ValidationResult"
}

### gui.server_events.event_items.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.ValidationResult"
}

### gui.server_events.event_items.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.ValidationResult"
}

### gui.server_events.event_items.ValidationResult.reason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.ValidationResult"
}

### gui.server_events.event_items.VehicleRequirements

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_handleCondition", 
    "clearItemsCache", 
    "getSuitableVehicles", 
    "isAnyVehicleAcceptable", 
    "isAvailable", 
    "itemsCache"
  ], 
  "bases": [
    "gui.server_events.parsers.ConditionsParser"
  ]
}

### gui.server_events.event_items.VehicleRequirements._handleCondition

- Kind: method
- Signature: (self, name, data, uniqueName, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.VehicleRequirements"
}

### gui.server_events.event_items.VehicleRequirements.clearItemsCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.VehicleRequirements"
}

### gui.server_events.event_items.VehicleRequirements.getSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.VehicleRequirements"
}

### gui.server_events.event_items.VehicleRequirements.isAnyVehicleAcceptable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.VehicleRequirements"
}

### gui.server_events.event_items.VehicleRequirements.isAvailable

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.VehicleRequirements"
}

### gui.server_events.event_items.WeeklyQuest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getInfo", 
    "getUserName"
  ], 
  "bases": [
    "gui.server_events.event_items.Quest"
  ]
}

### gui.server_events.event_items.WeeklyQuest.getInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.WeeklyQuest"
}

### gui.server_events.event_items.WeeklyQuest.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.WeeklyQuest"
}

### gui.server_events.event_items.WeeklyQuestBuilder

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

### gui.server_events.event_items.WeeklyQuestBuilder.buildQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.WeeklyQuestBuilder"
}

### gui.server_events.event_items.WeeklyQuestBuilder.isSuitableQuest

- Kind: method
- Signature: (cls, questType, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.WeeklyQuestBuilder"
}

### gui.server_events.event_items.WeeklyQuestInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCondition", 
    "_isCondition", 
    "getMainConditionId", 
    "getSpecialConditionIds"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.event_items.WeeklyQuestInfo._getCondition

- Kind: method
- Signature: (token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.WeeklyQuestInfo"
}

### gui.server_events.event_items.WeeklyQuestInfo._isCondition

- Kind: method
- Signature: (token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.WeeklyQuestInfo"
}

### gui.server_events.event_items.WeeklyQuestInfo.getMainConditionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.WeeklyQuestInfo"
}

### gui.server_events.event_items.WeeklyQuestInfo.getSpecialConditionIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.event_items.WeeklyQuestInfo"
}

### gui.server_events.event_items._PMS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_STATE"
  ]
}

### gui.server_events.event_items._getConditionLbl

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items._getTileIconPath

- Kind: function
- Signature: (tileIconID, prefix, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items._isBattleMattersQuestAvailable

- Kind: function
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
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
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "logging.RootLogger"
}

### gui.server_events.event_items.compareBonuses

- Kind: function
- Signature: (bonusName1, bonusName2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items.compareModifiers

- Kind: function
- Signature: (modName1, modName2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items.createAction

- Kind: function
- Signature: (eventType, aID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items.createQuest

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items.getBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items.getGroupTypeByID

- Kind: function
- Signature: (groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items.getIdxFromQuestID

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items.getLinkedActionID

- Kind: function
- Signature: (groupID, actions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items.getLocalizedData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items.getModifierObj

- Kind: function
- Signature: (name, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items.getQualificationBattlesCountFromID

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items.getQuestConfig

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items.getTileGrayOverIconPath

- Kind: function
- Signature: (tileIconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items.getTileGrayUpIconPath

- Kind: function
- Signature: (tileIconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items.getTileNormalOverIconPath

- Kind: function
- Signature: (tileIconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items.getTileNormalUpIconPath

- Kind: function
- Signature: (tileIconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items.isDailyQuest

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items.isPremium

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items.isQualificationQuestID

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items.isWeeklyQuest

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items.registerQuestBuilders

- Kind: function
- Signature: (questBuilders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.event_items.viewvalues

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

- gui.server_events.event_items.ABCMeta — DECLARES_METHOD → gui.server_events.event_items.ABCMeta._dump_registry (Runtime class dictionary)
- gui.server_events.event_items.ABCMeta — DECLARES_METHOD → gui.server_events.event_items.ABCMeta.register (Runtime class dictionary)
- gui.server_events.event_items.ABCMeta — INHERITS → __builtin__.type (Runtime class __bases__)
- gui.server_events.event_items.AccountRequirements — DECLARES_METHOD → gui.server_events.event_items.AccountRequirements._handleCondition (Runtime class dictionary)
- gui.server_events.event_items.AccountRequirements — DECLARES_METHOD → gui.server_events.event_items.AccountRequirements.clearItemsCache (Runtime class dictionary)
- gui.server_events.event_items.AccountRequirements — DECLARES_METHOD → gui.server_events.event_items.AccountRequirements.getTokens (Runtime class dictionary)
- gui.server_events.event_items.AccountRequirements — DECLARES_METHOD → gui.server_events.event_items.AccountRequirements.hasIGRCondition (Runtime class dictionary)
- gui.server_events.event_items.AccountRequirements — DECLARES_METHOD → gui.server_events.event_items.AccountRequirements.isAvailable (Runtime class dictionary)
- gui.server_events.event_items.AccountRequirements — INHERITS → gui.server_events.parsers.ConditionsParser (Runtime class __bases__)
- gui.server_events.event_items.ActionData — DECLARES_METHOD → gui.server_events.event_items.ActionData._asdict (Runtime class dictionary)
- gui.server_events.event_items.ActionData — DECLARES_METHOD → gui.server_events.event_items.ActionData._make (Runtime class dictionary)
- gui.server_events.event_items.ActionData — DECLARES_METHOD → gui.server_events.event_items.ActionData._replace (Runtime class dictionary)
- gui.server_events.event_items.ActionData — DECLARES_PROPERTY → gui.server_events.event_items.ActionData.discountObj (Runtime property descriptor)
- gui.server_events.event_items.ActionData — DECLARES_PROPERTY → gui.server_events.event_items.ActionData.priority (Runtime property descriptor)
- gui.server_events.event_items.ActionData — DECLARES_PROPERTY → gui.server_events.event_items.ActionData.uiDecoration (Runtime property descriptor)
- gui.server_events.event_items.ActionData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.server_events.event_items.Action — DECLARES_METHOD → gui.server_events.event_items.Action.getActions (Runtime class dictionary)
- gui.server_events.event_items.Action — DECLARES_METHOD → gui.server_events.event_items.Action.getModifiers (Runtime class dictionary)
- gui.server_events.event_items.Action — DECLARES_METHOD → gui.server_events.event_items.Action.getModifiersDict (Runtime class dictionary)
- gui.server_events.event_items.Action — DECLARES_METHOD → gui.server_events.event_items.Action.getUserType (Runtime class dictionary)
- gui.server_events.event_items.Action — DECLARES_PROPERTY → gui.server_events.event_items.Action.linkedQuests (Runtime property descriptor)
- gui.server_events.event_items.Action — INHERITS → gui.server_events.event_items.ServerEventAbstract (Runtime class __bases__)
- gui.server_events.event_items.BattleMattersQuestBuilder — DECLARES_METHOD → gui.server_events.event_items.BattleMattersQuestBuilder.buildQuest (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersQuestBuilder — DECLARES_METHOD → gui.server_events.event_items.BattleMattersQuestBuilder.isSuitableQuest (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersQuestBuilder — INHERITS → gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- gui.server_events.event_items.BattleMattersQuest — DECLARES_METHOD → gui.server_events.event_items.BattleMattersQuest._checkConditions (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersQuest — DECLARES_METHOD → gui.server_events.event_items.BattleMattersQuest.getConditionLbl (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersQuest — DECLARES_METHOD → gui.server_events.event_items.BattleMattersQuest.getDescription (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersQuest — DECLARES_METHOD → gui.server_events.event_items.BattleMattersQuest.getOrder (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersQuest — DECLARES_METHOD → gui.server_events.event_items.BattleMattersQuest.getUserName (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersQuest — INHERITS → gui.server_events.event_items.Quest (Runtime class __bases__)
- gui.server_events.event_items.BattleMattersTokenQuestBuilder — DECLARES_METHOD → gui.server_events.event_items.BattleMattersTokenQuestBuilder.buildQuest (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersTokenQuestBuilder — DECLARES_METHOD → gui.server_events.event_items.BattleMattersTokenQuestBuilder.isSuitableQuest (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersTokenQuestBuilder — INHERITS → gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- gui.server_events.event_items.BattleMattersTokenQuest — DECLARES_METHOD → gui.server_events.event_items.BattleMattersTokenQuest._checkConditions (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersTokenQuest — DECLARES_METHOD → gui.server_events.event_items.BattleMattersTokenQuest.getConditionLbl (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersTokenQuest — DECLARES_METHOD → gui.server_events.event_items.BattleMattersTokenQuest.getDescription (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersTokenQuest — DECLARES_METHOD → gui.server_events.event_items.BattleMattersTokenQuest.getOrder (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersTokenQuest — DECLARES_METHOD → gui.server_events.event_items.BattleMattersTokenQuest.getUserName (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersTokenQuest — INHERITS → gui.server_events.event_items.TokenQuest (Runtime class __bases__)
- gui.server_events.event_items.BonusConditions — DECLARES_METHOD → gui.server_events.event_items.BonusConditions._handleCondition (Runtime class dictionary)
- gui.server_events.event_items.BonusConditions — DECLARES_METHOD → gui.server_events.event_items.BonusConditions.getBonusLimit (Runtime class dictionary)
- gui.server_events.event_items.BonusConditions — DECLARES_METHOD → gui.server_events.event_items.BonusConditions.getGroupByValue (Runtime class dictionary)
- gui.server_events.event_items.BonusConditions — DECLARES_METHOD → gui.server_events.event_items.BonusConditions.getProgress (Runtime class dictionary)
- gui.server_events.event_items.BonusConditions — DECLARES_METHOD → gui.server_events.event_items.BonusConditions.isDaily (Runtime class dictionary)
- gui.server_events.event_items.BonusConditions — DECLARES_METHOD → gui.server_events.event_items.BonusConditions.isGroupProgressCompleted (Runtime class dictionary)
- gui.server_events.event_items.BonusConditions — DECLARES_METHOD → gui.server_events.event_items.BonusConditions.isInRow (Runtime class dictionary)
- gui.server_events.event_items.BonusConditions — DECLARES_METHOD → gui.server_events.event_items.BonusConditions.isWeekly (Runtime class dictionary)
- gui.server_events.event_items.BonusConditions — INHERITS → gui.server_events.parsers.ConditionsParser (Runtime class __bases__)
- gui.server_events.event_items.CONTITIONS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.DEFAULTS_GROUPS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.DailyEpicTokenQuest — DECLARES_METHOD → gui.server_events.event_items.DailyEpicTokenQuest.getDescription (Runtime class dictionary)
- gui.server_events.event_items.DailyEpicTokenQuest — DECLARES_METHOD → gui.server_events.event_items.DailyEpicTokenQuest.getUserName (Runtime class dictionary)
- gui.server_events.event_items.DailyEpicTokenQuest — INHERITS → gui.server_events.event_items.TokenQuest (Runtime class __bases__)
- gui.server_events.event_items.DailyQuestBuilder — DECLARES_METHOD → gui.server_events.event_items.DailyQuestBuilder.buildQuest (Runtime class dictionary)
- gui.server_events.event_items.DailyQuestBuilder — DECLARES_METHOD → gui.server_events.event_items.DailyQuestBuilder.isSuitableQuest (Runtime class dictionary)
- gui.server_events.event_items.DailyQuestBuilder — INHERITS → gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- gui.server_events.event_items.DailyQuest — DECLARES_METHOD → gui.server_events.event_items.DailyQuest.getLevel (Runtime class dictionary)
- gui.server_events.event_items.DailyQuest — DECLARES_METHOD → gui.server_events.event_items.DailyQuest.getSortKey (Runtime class dictionary)
- gui.server_events.event_items.DailyQuest — DECLARES_METHOD → gui.server_events.event_items.DailyQuest.getUserName (Runtime class dictionary)
- gui.server_events.event_items.DailyQuest — DECLARES_METHOD → gui.server_events.event_items.DailyQuest.isBonus (Runtime class dictionary)
- gui.server_events.event_items.DailyQuest — INHERITS → gui.server_events.event_items.Quest (Runtime class __bases__)
- gui.server_events.event_items.DailyTokenQuestBuilder — DECLARES_METHOD → gui.server_events.event_items.DailyTokenQuestBuilder.buildQuest (Runtime class dictionary)
- gui.server_events.event_items.DailyTokenQuestBuilder — DECLARES_METHOD → gui.server_events.event_items.DailyTokenQuestBuilder.isSuitableQuest (Runtime class dictionary)
- gui.server_events.event_items.DailyTokenQuestBuilder — INHERITS → gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- gui.server_events.event_items.GroupQuestBuilder — DECLARES_METHOD → gui.server_events.event_items.GroupQuestBuilder.buildQuest (Runtime class dictionary)
- gui.server_events.event_items.GroupQuestBuilder — DECLARES_METHOD → gui.server_events.event_items.GroupQuestBuilder.isSuitableQuest (Runtime class dictionary)
- gui.server_events.event_items.GroupQuestBuilder — INHERITS → gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- gui.server_events.event_items.Group — DECLARES_METHOD → gui.server_events.event_items.Group.getGroupContent (Runtime class dictionary)
- gui.server_events.event_items.Group — DECLARES_METHOD → gui.server_events.event_items.Group.getGroupEvents (Runtime class dictionary)
- gui.server_events.event_items.Group — DECLARES_METHOD → gui.server_events.event_items.Group.getLinkedAction (Runtime class dictionary)
- gui.server_events.event_items.Group — DECLARES_METHOD → gui.server_events.event_items.Group.getMainQuest (Runtime class dictionary)
- gui.server_events.event_items.Group — DECLARES_METHOD → gui.server_events.event_items.Group.getUserName (Runtime class dictionary)
- gui.server_events.event_items.Group — DECLARES_METHOD → gui.server_events.event_items.Group.isMapsTrainingQuest (Runtime class dictionary)
- gui.server_events.event_items.Group — DECLARES_METHOD → gui.server_events.event_items.Group.isMarathon (Runtime class dictionary)
- gui.server_events.event_items.Group — DECLARES_METHOD → gui.server_events.event_items.Group.isPremium (Runtime class dictionary)
- gui.server_events.event_items.Group — DECLARES_METHOD → gui.server_events.event_items.Group.isRegularQuest (Runtime class dictionary)
- gui.server_events.event_items.Group — INHERITS → gui.server_events.event_items.ServerEventAbstract (Runtime class __bases__)
- gui.server_events.event_items.IConnectionManager — DECLARES_METHOD → gui.server_events.event_items.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.server_events.event_items.IConnectionManager — DECLARES_METHOD → gui.server_events.event_items.IConnectionManager.disconnect (Runtime class dictionary)
- gui.server_events.event_items.IConnectionManager — DECLARES_METHOD → gui.server_events.event_items.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.server_events.event_items.IConnectionManager — DECLARES_METHOD → gui.server_events.event_items.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.server_events.event_items.IConnectionManager — DECLARES_METHOD → gui.server_events.event_items.IConnectionManager.isConnected (Runtime class dictionary)
- gui.server_events.event_items.IConnectionManager — DECLARES_METHOD → gui.server_events.event_items.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.server_events.event_items.IConnectionManager — DECLARES_METHOD → gui.server_events.event_items.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.server_events.event_items.IConnectionManager — DECLARES_METHOD → gui.server_events.event_items.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.server_events.event_items.IConnectionManager — DECLARES_METHOD → gui.server_events.event_items.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.server_events.event_items.IConnectionManager — DECLARES_METHOD → gui.server_events.event_items.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.server_events.event_items.IConnectionManager — DECLARES_METHOD → gui.server_events.event_items.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.server_events.event_items.IConnectionManager — DECLARES_PROPERTY → gui.server_events.event_items.IConnectionManager.areaID (Runtime property descriptor)
- gui.server_events.event_items.IConnectionManager — DECLARES_PROPERTY → gui.server_events.event_items.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.server_events.event_items.IConnectionManager — DECLARES_PROPERTY → gui.server_events.event_items.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.server_events.event_items.IConnectionManager — DECLARES_PROPERTY → gui.server_events.event_items.IConnectionManager.databaseID (Runtime property descriptor)
- gui.server_events.event_items.IConnectionManager — DECLARES_PROPERTY → gui.server_events.event_items.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.server_events.event_items.IConnectionManager — DECLARES_PROPERTY → gui.server_events.event_items.IConnectionManager.loginName (Runtime property descriptor)
- gui.server_events.event_items.IConnectionManager — DECLARES_PROPERTY → gui.server_events.event_items.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.server_events.event_items.IConnectionManager — DECLARES_PROPERTY → gui.server_events.event_items.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.server_events.event_items.IConnectionManager — DECLARES_PROPERTY → gui.server_events.event_items.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.server_events.event_items.IConnectionManager — DECLARES_PROPERTY → gui.server_events.event_items.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.server_events.event_items.IConnectionManager — DECLARES_PROPERTY → gui.server_events.event_items.IConnectionManager.url (Runtime property descriptor)
- gui.server_events.event_items.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.clear (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.fini (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getActions (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getEvents (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getGroups (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getQuests (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.init (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.start (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.stop (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_METHOD → gui.server_events.event_items.IEventsCache.update (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache — DECLARES_PROPERTY → gui.server_events.event_items.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.event_items.IEventsCache — DECLARES_PROPERTY → gui.server_events.event_items.IEventsCache.isStarted (Runtime property descriptor)
- gui.server_events.event_items.IEventsCache — DECLARES_PROPERTY → gui.server_events.event_items.IEventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.event_items.IEventsCache — DECLARES_PROPERTY → gui.server_events.event_items.IEventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.event_items.IEventsCache — DECLARES_PROPERTY → gui.server_events.event_items.IEventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.event_items.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.IItemsCache — DECLARES_METHOD → gui.server_events.event_items.IItemsCache.fini (Runtime class dictionary)
- gui.server_events.event_items.IItemsCache — DECLARES_METHOD → gui.server_events.event_items.IItemsCache.init (Runtime class dictionary)
- gui.server_events.event_items.IItemsCache — DECLARES_METHOD → gui.server_events.event_items.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.server_events.event_items.IItemsCache — DECLARES_METHOD → gui.server_events.event_items.IItemsCache.update (Runtime class dictionary)
- gui.server_events.event_items.IItemsCache — DECLARES_PROPERTY → gui.server_events.event_items.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.server_events.event_items.IItemsCache — DECLARES_PROPERTY → gui.server_events.event_items.IItemsCache.items (Runtime property descriptor)
- gui.server_events.event_items.IItemsCache — DECLARES_PROPERTY → gui.server_events.event_items.IItemsCache.waitForSync (Runtime property descriptor)
- gui.server_events.event_items.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.clear (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.update (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_METHOD → gui.server_events.event_items.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext — DECLARES_PROPERTY → gui.server_events.event_items.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.server_events.event_items.ILobbyContext — DECLARES_PROPERTY → gui.server_events.event_items.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.server_events.event_items.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.IQuestBuilder — DECLARES_METHOD → gui.server_events.event_items.IQuestBuilder.buildQuest (Runtime class dictionary)
- gui.server_events.event_items.IQuestBuilder — DECLARES_METHOD → gui.server_events.event_items.IQuestBuilder.isSuitableQuest (Runtime class dictionary)
- gui.server_events.event_items.IQuestBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.MapsTrainingPostBattleConditions — DECLARES_METHOD → gui.server_events.event_items.MapsTrainingPostBattleConditions._handleCondition (Runtime class dictionary)
- gui.server_events.event_items.MapsTrainingPostBattleConditions — INHERITS → gui.server_events.parsers.PostBattleConditions (Runtime class __bases__)
- gui.server_events.event_items.MapsTrainingQuestBuilder — DECLARES_METHOD → gui.server_events.event_items.MapsTrainingQuestBuilder.buildQuest (Runtime class dictionary)
- gui.server_events.event_items.MapsTrainingQuestBuilder — DECLARES_METHOD → gui.server_events.event_items.MapsTrainingQuestBuilder.isSuitableQuest (Runtime class dictionary)
- gui.server_events.event_items.MapsTrainingQuestBuilder — INHERITS → gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- gui.server_events.event_items.MapsTrainingQuest — DECLARES_METHOD → gui.server_events.event_items.MapsTrainingQuest.getUserName (Runtime class dictionary)
- gui.server_events.event_items.MapsTrainingQuest — INHERITS → gui.server_events.event_items.Quest (Runtime class __bases__)
- gui.server_events.event_items.MotiveQuestBuilder — DECLARES_METHOD → gui.server_events.event_items.MotiveQuestBuilder.buildQuest (Runtime class dictionary)
- gui.server_events.event_items.MotiveQuestBuilder — DECLARES_METHOD → gui.server_events.event_items.MotiveQuestBuilder.isSuitableQuest (Runtime class dictionary)
- gui.server_events.event_items.MotiveQuestBuilder — INHERITS → gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- gui.server_events.event_items.MotiveQuest — DECLARES_METHOD → gui.server_events.event_items.MotiveQuest.getAwardMsg (Runtime class dictionary)
- gui.server_events.event_items.MotiveQuest — DECLARES_METHOD → gui.server_events.event_items.MotiveQuest.getDescription (Runtime class dictionary)
- gui.server_events.event_items.MotiveQuest — DECLARES_METHOD → gui.server_events.event_items.MotiveQuest.getGroupID (Runtime class dictionary)
- gui.server_events.event_items.MotiveQuest — DECLARES_METHOD → gui.server_events.event_items.MotiveQuest.getParents (Runtime class dictionary)
- gui.server_events.event_items.MotiveQuest — DECLARES_METHOD → gui.server_events.event_items.MotiveQuest.getRequirementsStr (Runtime class dictionary)
- gui.server_events.event_items.MotiveQuest — DECLARES_METHOD → gui.server_events.event_items.MotiveQuest.getTips (Runtime class dictionary)
- gui.server_events.event_items.MotiveQuest — DECLARES_METHOD → gui.server_events.event_items.MotiveQuest.getUserName (Runtime class dictionary)
- gui.server_events.event_items.MotiveQuest — INHERITS → gui.server_events.event_items.Quest (Runtime class __bases__)
- gui.server_events.event_items.PERSONAL_MISSIONS_30 — DECLARES_METHOD → gui.server_events.event_items.PERSONAL_MISSIONS_30.chainNameByRole (Runtime class dictionary)
- gui.server_events.event_items.PERSONAL_MISSIONS_30 — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.event_items.PERSONAL_MISSIONS.chainNameByVehicleType (Runtime class dictionary)
- gui.server_events.event_items.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.event_items.PERSONAL_MISSIONS.getAllianceChainTooltipDescr (Runtime class dictionary)
- gui.server_events.event_items.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.event_items.PERSONAL_MISSIONS.getAllianceDetails (Runtime class dictionary)
- gui.server_events.event_items.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.event_items.PERSONAL_MISSIONS.getAllianceName (Runtime class dictionary)
- gui.server_events.event_items.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.event_items.PERSONAL_MISSIONS.getMultiplierDescr (Runtime class dictionary)
- gui.server_events.event_items.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.event_items.PERSONAL_MISSIONS.sheetNoVehicleWarning (Runtime class dictionary)
- gui.server_events.event_items.PERSONAL_MISSIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.PMCampaign — DECLARES_METHOD → gui.server_events.event_items.PMCampaign.addOperation (Runtime class dictionary)
- gui.server_events.event_items.PMCampaign — DECLARES_METHOD → gui.server_events.event_items.PMCampaign.getCampaignFinishedQuest (Runtime class dictionary)
- gui.server_events.event_items.PMCampaign — DECLARES_METHOD → gui.server_events.event_items.PMCampaign.getID (Runtime class dictionary)
- gui.server_events.event_items.PMCampaign — DECLARES_METHOD → gui.server_events.event_items.PMCampaign.getName (Runtime class dictionary)
- gui.server_events.event_items.PMCampaign — DECLARES_METHOD → gui.server_events.event_items.PMCampaign.getOperations (Runtime class dictionary)
- gui.server_events.event_items.PMCampaign — DECLARES_METHOD → gui.server_events.event_items.PMCampaign.getUserDescription (Runtime class dictionary)
- gui.server_events.event_items.PMCampaign — DECLARES_METHOD → gui.server_events.event_items.PMCampaign.getUserName (Runtime class dictionary)
- gui.server_events.event_items.PMCampaign — DECLARES_METHOD → gui.server_events.event_items.PMCampaign.isFullCompleted (Runtime class dictionary)
- gui.server_events.event_items.PMCampaign — DECLARES_METHOD → gui.server_events.event_items.PMCampaign.isStarted (Runtime class dictionary)
- gui.server_events.event_items.PMCampaign — DECLARES_METHOD → gui.server_events.event_items.PMCampaign.isUnlocked (Runtime class dictionary)
- gui.server_events.event_items.PMCampaign — DECLARES_METHOD → gui.server_events.event_items.PMCampaign.updateProgress (Runtime class dictionary)
- gui.server_events.event_items.PMCampaign — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation._PMOperation__getOperationMissionCategoryIconPath (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation._PMOperation__getVehDetailsFromTokens (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.addQuest (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getAchievements (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getAllianceID (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getAwardListRewardHonorQuest (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getBonuses (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getBranch (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getBranchName (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getCampaignID (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getChainByClassifierAttr (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getChainClassifier (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getChainDescription (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getChainIcon (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getChainMajorTag (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getChainName (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getChainSize (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getChainSortKey (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getChainTotalTokensCount (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getChainsCount (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getCompletedFinalQuests (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getCompletedQuests (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getFinalQuests (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getFreeTokensCount (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getFreeTokensTotalCount (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getFullCompletedQuests (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getID (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getIconID (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getInProgressQuests (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getInitialQuests (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getIterationChain (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getMaxPmPointsCount (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getName (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getNextOperationIDs (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getPMAwardListVehicleBonus (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getPawnedQuests (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getPrice (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getQuests (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getQuestsByFilter (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getQuestsCount (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getQuestsInChainByFilter (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getRequiredVehicleLevel (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getRewardQuest (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getShortUserName (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getSmallChainIcon (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getTokens (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getTokensCount (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getTokensPawnedCount (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getTotalPmPointsCount (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getTotalTokensCount (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getUserDescription (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getUserName (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getVehDetails (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.getVehicleBonus (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.hasCollectedAllPoints (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.hasRequiredVehicles (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.isActive (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.isAvailable (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.isAwardAchieved (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.isCompleted (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.isDisabled (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.isFullCompleted (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.isInProgress (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.isPaused (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.isStarted (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.isUnlocked (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.isWithAwardListBranch (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.isWithoutAwardListBranch (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.setDisabledState (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.setRequiredVehicleLevel (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — DECLARES_METHOD → gui.server_events.event_items.PMOperation.updateProgress (Runtime class dictionary)
- gui.server_events.event_items.PMOperation — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.PM_BRANCH — INHERITS → potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.server_events.event_items.PM_FLAG — INHERITS → potapov_quests.PQ_FLAG (Runtime class __bases__)
- gui.server_events.event_items.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.server_events.event_items.PersonalMissionsProgressRequester._PersonalMissionsProgressRequester__getQuestsData (Runtime class dictionary)
- gui.server_events.event_items.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.server_events.event_items.PersonalMissionsProgressRequester._PersonalMissionsProgressRequester__getReqularProgress (Runtime class dictionary)
- gui.server_events.event_items.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.server_events.event_items.PersonalMissionsProgressRequester.clear (Runtime class dictionary)
- gui.server_events.event_items.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.server_events.event_items.PersonalMissionsProgressRequester.getActiveCampaigns (Runtime class dictionary)
- gui.server_events.event_items.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.server_events.event_items.PersonalMissionsProgressRequester.getConditionsProgressByID (Runtime class dictionary)
- gui.server_events.event_items.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.server_events.event_items.PersonalMissionsProgressRequester.getPersonalMissionProgress (Runtime class dictionary)
- gui.server_events.event_items.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.server_events.event_items.PersonalMissionsProgressRequester.getPersonalMissionsFreeSlots (Runtime class dictionary)
- gui.server_events.event_items.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.server_events.event_items.PersonalMissionsProgressRequester.getSelectedPersonalMissionsIDs (Runtime class dictionary)
- gui.server_events.event_items.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.server_events.event_items.PersonalMissionsProgressRequester.getTankmanLastIDs (Runtime class dictionary)
- gui.server_events.event_items.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.server_events.event_items.PersonalMissionsProgressRequester.isCampaignActive (Runtime class dictionary)
- gui.server_events.event_items.PersonalMissionsProgressRequester — DECLARES_METHOD → gui.server_events.event_items.PersonalMissionsProgressRequester.request (Runtime class dictionary)
- gui.server_events.event_items.PersonalMissionsProgressRequester — INHERITS → gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester (Runtime class __bases__)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission._PersonalMission__checkForFlags (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission._PersonalMission__checkForStates (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.areTokensPawned (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.canBePawned (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.canBeSelected (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.clearConditionState (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.getAddQuestID (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.getBonuses (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.getCampaignID (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.getChainID (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.getConditionsConfig (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.getConditionsProgress (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.getDummyHeaderType (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.getGeneralQuestID (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.getInternalID (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.getMainQuestID (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.getMajorTag (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.getOperationID (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.getPMType (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.getPawnCost (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.getQuestBranch (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.getQuestBranchName (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.getQuestClassifier (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.getShortUserName (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.getTankmanBonus (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.getUserAdvice (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.getUserDescription (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.getUserName (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.getUserType (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.getVehMaxLevel (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.getVehMinLevel (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.hasAdditionalConditions (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.hasCompletedAllMissionConditions (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.hasCompletedUniqueBattleConditions (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.hasProgress (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.hasRequiredVehicles (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.isAmongUsedQuestVehicle (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.isAvailable (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.isAvailableToPerform (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.isCompleted (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.isDisabled (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.isDone (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.isFinal (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.isFullCompleted (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.isInProgress (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.isInitial (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.isMainCompleted (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.isOneBattleQuest (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.isUnlocked (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.needToGetAddReward (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.needToGetAllReward (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.needToGetMainReward (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.needToGetReward (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.needToGetTankWoman (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.setCanBePawned (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.setDisabledState (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.setMissionConditionState (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.setRequiredVehiclesPresence (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.updatePqStateInBattle (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_METHOD → gui.server_events.event_items.PersonalMission.updateProgress (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission — DECLARES_PROPERTY → gui.server_events.event_items.PersonalMission.isOnPause (Runtime property descriptor)
- gui.server_events.event_items.PersonalMission — INHERITS → gui.server_events.event_items.ServerEventAbstract (Runtime class __bases__)
- gui.server_events.event_items.PersonalQuestBuilder — DECLARES_METHOD → gui.server_events.event_items.PersonalQuestBuilder.buildQuest (Runtime class dictionary)
- gui.server_events.event_items.PersonalQuestBuilder — DECLARES_METHOD → gui.server_events.event_items.PersonalQuestBuilder.isSuitableQuest (Runtime class dictionary)
- gui.server_events.event_items.PersonalQuestBuilder — INHERITS → gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- gui.server_events.event_items.PersonalQuest — DECLARES_METHOD → gui.server_events.event_items.PersonalQuest.getFinishTime (Runtime class dictionary)
- gui.server_events.event_items.PersonalQuest — DECLARES_METHOD → gui.server_events.event_items.PersonalQuest.getFinishTimeRawInUTC (Runtime class dictionary)
- gui.server_events.event_items.PersonalQuest — DECLARES_METHOD → gui.server_events.event_items.PersonalQuest.getRequiredToken (Runtime class dictionary)
- gui.server_events.event_items.PersonalQuest — INHERITS → gui.server_events.event_items.Quest (Runtime class __bases__)
- gui.server_events.event_items.PostBattleConditions — DECLARES_METHOD → gui.server_events.event_items.PostBattleConditions._handleCondition (Runtime class dictionary)
- gui.server_events.event_items.PostBattleConditions — INHERITS → gui.server_events.parsers.ConditionsParser (Runtime class __bases__)
- gui.server_events.event_items.PreBattleConditions — DECLARES_METHOD → gui.server_events.event_items.PreBattleConditions._handleCondition (Runtime class dictionary)
- gui.server_events.event_items.PreBattleConditions — INHERITS → gui.server_events.parsers.ConditionsParser (Runtime class __bases__)
- gui.server_events.event_items.PremiumQuestBuilder — DECLARES_METHOD → gui.server_events.event_items.PremiumQuestBuilder.buildQuest (Runtime class dictionary)
- gui.server_events.event_items.PremiumQuestBuilder — DECLARES_METHOD → gui.server_events.event_items.PremiumQuestBuilder.isSuitableQuest (Runtime class dictionary)
- gui.server_events.event_items.PremiumQuestBuilder — INHERITS → gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- gui.server_events.event_items.PremiumQuest — DECLARES_METHOD → gui.server_events.event_items.PremiumQuest.getUserName (Runtime class dictionary)
- gui.server_events.event_items.PremiumQuest — INHERITS → gui.server_events.event_items.Quest (Runtime class __bases__)
- gui.server_events.event_items.QUESTS — DECLARES_METHOD → gui.server_events.event_items.QUESTS.getActionDescription (Runtime class dictionary)
- gui.server_events.event_items.QUESTS — DECLARES_METHOD → gui.server_events.event_items.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.server_events.event_items.QUESTS — DECLARES_METHOD → gui.server_events.event_items.QUESTS.getBonusName (Runtime class dictionary)
- gui.server_events.event_items.QUESTS — DECLARES_METHOD → gui.server_events.event_items.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.server_events.event_items.QUESTS — DECLARES_METHOD → gui.server_events.event_items.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.server_events.event_items.QUESTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest._Quest__checkGroupedCompletion (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest._Quest__getVehicleStyleBonuses (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest._bonusDecorator (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest._checkConditions (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest._checkVehicleConditions (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest.getBonusCount (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest.getBonuses (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest.getChildren (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest.getCompensation (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest.getConditionsDescription (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest.getGroupType (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest.getParents (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest.getParentsName (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest.getProgressData (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest.getProgressExpiryTime (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest.getRawBonuses (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest.getSuitableVehicles (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest.getUserType (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest.hasBonusType (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest.hasPremIGRVehBonus (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest.isAvailable (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest.isCompensationPossible (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest.isCompleted (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest.isCompletedByGroup (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest.postBattleInfo (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest.setChildren (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest.setParents (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest.setParentsName (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest.shouldBeShown (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_METHOD → gui.server_events.event_items.Quest.showMissionAction (Runtime class dictionary)
- gui.server_events.event_items.Quest — DECLARES_PROPERTY → gui.server_events.event_items.Quest.linkedActions (Runtime property descriptor)
- gui.server_events.event_items.Quest — INHERITS → gui.server_events.event_items.ServerEventAbstract (Runtime class __bases__)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getResource (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — DECLARES_METHOD → gui.server_events.event_items.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.RankedQuestBuilder — DECLARES_METHOD → gui.server_events.event_items.RankedQuestBuilder.buildQuest (Runtime class dictionary)
- gui.server_events.event_items.RankedQuestBuilder — DECLARES_METHOD → gui.server_events.event_items.RankedQuestBuilder.isSuitableQuest (Runtime class dictionary)
- gui.server_events.event_items.RankedQuestBuilder — INHERITS → gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- gui.server_events.event_items.RankedQuest — DECLARES_METHOD → gui.server_events.event_items.RankedQuest._RankedQuest__dictMaker (Runtime class dictionary)
- gui.server_events.event_items.RankedQuest — DECLARES_METHOD → gui.server_events.event_items.RankedQuest._RankedQuest__parseRankSeasonData (Runtime class dictionary)
- gui.server_events.event_items.RankedQuest — DECLARES_METHOD → gui.server_events.event_items.RankedQuest.getCycleID (Runtime class dictionary)
- gui.server_events.event_items.RankedQuest — DECLARES_METHOD → gui.server_events.event_items.RankedQuest.getQualificationBattlesCount (Runtime class dictionary)
- gui.server_events.event_items.RankedQuest — DECLARES_METHOD → gui.server_events.event_items.RankedQuest.getRank (Runtime class dictionary)
- gui.server_events.event_items.RankedQuest — DECLARES_METHOD → gui.server_events.event_items.RankedQuest.getSeasonID (Runtime class dictionary)
- gui.server_events.event_items.RankedQuest — DECLARES_METHOD → gui.server_events.event_items.RankedQuest.isForRank (Runtime class dictionary)
- gui.server_events.event_items.RankedQuest — DECLARES_METHOD → gui.server_events.event_items.RankedQuest.isProcessedAtCycleEnd (Runtime class dictionary)
- gui.server_events.event_items.RankedQuest — DECLARES_METHOD → gui.server_events.event_items.RankedQuest.isQualificationQuest (Runtime class dictionary)
- gui.server_events.event_items.RankedQuest — INHERITS → gui.server_events.event_items.Quest (Runtime class __bases__)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract._ServerEventAbstract__isForCurrentPeriphery (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract._checkConditions (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract._checkVehicleConditions (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract._getTokenSaleState (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.getActiveTimeIntervals (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.getBonuses (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.getData (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.getDescription (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.getFinishTime (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.getFinishTimeLeft (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.getFinishTimeRaw (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.getFinishTimeRawInUTC (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.getGroupID (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.getID (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.getIconID (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.getNearestActivityTimeLeft (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.getNotificationText (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.getParents (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.getParentsName (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.getPriority (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.getStartTime (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.getStartTimeLeft (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.getStartTimeRaw (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.getTimeFromStartTillNow (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.getType (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.getUserName (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.getUserType (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.getWeekDays (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.hasPremIGRVehBonus (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.isAvailable (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.isCompleted (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.isGuiDisabled (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.isHidden (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.isIGR (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.isOutOfDate (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.isRawAvailable (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.isShowedPostBattle (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.isStarted (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.isTokensOnSale (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.isTokensOnSaleDynamic (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.isValidVehicleCondition (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — DECLARES_METHOD → gui.server_events.event_items.ServerEventAbstract.setGroupID (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus._SimpleBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus._format (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus._getWrappedBonusList (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.carouselFormat (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.format (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.formatValue (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.formattedList (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.getCompensationReason (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.getContext (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.getDescription (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.getIcon (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.getIconBySize (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.getIconLabel (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.getIconResource (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.getLightViewModelData (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.getList (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.getName (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.getTooltip (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.getTooltipData (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.getTooltipIcon (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.getValue (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.getWrappedEpicBonusList (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.hasIconFormat (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.isCompensation (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.isEqual (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.isShowInGUI (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.setValue (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.updateContext (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — DECLARES_METHOD → gui.server_events.event_items.SimpleBonus.wrapToItemsPack (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.TOKEN_SHOP — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.TokenQuestAccountRequirements — DECLARES_METHOD → gui.server_events.event_items.TokenQuestAccountRequirements._handleCondition (Runtime class dictionary)
- gui.server_events.event_items.TokenQuestAccountRequirements — INHERITS → gui.server_events.parsers.AccountRequirements (Runtime class __bases__)
- gui.server_events.event_items.TokenQuestBuilder — DECLARES_METHOD → gui.server_events.event_items.TokenQuestBuilder.buildQuest (Runtime class dictionary)
- gui.server_events.event_items.TokenQuestBuilder — DECLARES_METHOD → gui.server_events.event_items.TokenQuestBuilder.isSuitableQuest (Runtime class dictionary)
- gui.server_events.event_items.TokenQuestBuilder — INHERITS → gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- gui.server_events.event_items.TokenQuest — DECLARES_METHOD → gui.server_events.event_items.TokenQuest._checkConditions (Runtime class dictionary)
- gui.server_events.event_items.TokenQuest — INHERITS → gui.server_events.event_items.Quest (Runtime class __bases__)
- gui.server_events.event_items.ValidationResult — DECLARES_METHOD → gui.server_events.event_items.ValidationResult._asdict (Runtime class dictionary)
- gui.server_events.event_items.ValidationResult — DECLARES_METHOD → gui.server_events.event_items.ValidationResult._make (Runtime class dictionary)
- gui.server_events.event_items.ValidationResult — DECLARES_METHOD → gui.server_events.event_items.ValidationResult._replace (Runtime class dictionary)
- gui.server_events.event_items.ValidationResult — DECLARES_PROPERTY → gui.server_events.event_items.ValidationResult.isValid (Runtime property descriptor)
- gui.server_events.event_items.ValidationResult — DECLARES_PROPERTY → gui.server_events.event_items.ValidationResult.reason (Runtime property descriptor)
- gui.server_events.event_items.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.server_events.event_items.VehicleRequirements — DECLARES_METHOD → gui.server_events.event_items.VehicleRequirements._handleCondition (Runtime class dictionary)
- gui.server_events.event_items.VehicleRequirements — DECLARES_METHOD → gui.server_events.event_items.VehicleRequirements.clearItemsCache (Runtime class dictionary)
- gui.server_events.event_items.VehicleRequirements — DECLARES_METHOD → gui.server_events.event_items.VehicleRequirements.getSuitableVehicles (Runtime class dictionary)
- gui.server_events.event_items.VehicleRequirements — DECLARES_METHOD → gui.server_events.event_items.VehicleRequirements.isAnyVehicleAcceptable (Runtime class dictionary)
- gui.server_events.event_items.VehicleRequirements — DECLARES_METHOD → gui.server_events.event_items.VehicleRequirements.isAvailable (Runtime class dictionary)
- gui.server_events.event_items.VehicleRequirements — INHERITS → gui.server_events.parsers.ConditionsParser (Runtime class __bases__)
- gui.server_events.event_items.WeeklyQuestBuilder — DECLARES_METHOD → gui.server_events.event_items.WeeklyQuestBuilder.buildQuest (Runtime class dictionary)
- gui.server_events.event_items.WeeklyQuestBuilder — DECLARES_METHOD → gui.server_events.event_items.WeeklyQuestBuilder.isSuitableQuest (Runtime class dictionary)
- gui.server_events.event_items.WeeklyQuestBuilder — INHERITS → gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- gui.server_events.event_items.WeeklyQuestInfo — DECLARES_METHOD → gui.server_events.event_items.WeeklyQuestInfo._getCondition (Runtime class dictionary)
- gui.server_events.event_items.WeeklyQuestInfo — DECLARES_METHOD → gui.server_events.event_items.WeeklyQuestInfo._isCondition (Runtime class dictionary)
- gui.server_events.event_items.WeeklyQuestInfo — DECLARES_METHOD → gui.server_events.event_items.WeeklyQuestInfo.getMainConditionId (Runtime class dictionary)
- gui.server_events.event_items.WeeklyQuestInfo — DECLARES_METHOD → gui.server_events.event_items.WeeklyQuestInfo.getSpecialConditionIds (Runtime class dictionary)
- gui.server_events.event_items.WeeklyQuestInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.WeeklyQuest — DECLARES_METHOD → gui.server_events.event_items.WeeklyQuest.getInfo (Runtime class dictionary)
- gui.server_events.event_items.WeeklyQuest — DECLARES_METHOD → gui.server_events.event_items.WeeklyQuest.getUserName (Runtime class dictionary)
- gui.server_events.event_items.WeeklyQuest — INHERITS → gui.server_events.event_items.Quest (Runtime class __bases__)
- gui.server_events.event_items._PMS — INHERITS → potapov_quests.PQ_STATE (Runtime class __bases__)
- gui.server_events.event_items — EXPOSES_RUNTIME_INSTANCE → logging.RootLogger (Instance found in module global namespace)
- gui.server_events.event_items — IMPORTS → constants (Runtime module namespace reference)
- gui.server_events.event_items — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.server_events.event_items — IMPORTS → gui.server_events.events_helpers (Runtime module namespace reference)
- gui.server_events.event_items — IMPORTS → gui.server_events.finders (Runtime module namespace reference)
- gui.server_events.event_items — IMPORTS → gui.shared.gui_items.Vehicle (Runtime module namespace reference)
- gui.server_events.event_items — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.server_events.event_items — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.server_events.event_items — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.server_events.event_items — IMPORTS → logging (Runtime module namespace reference)
- gui.server_events.event_items — IMPORTS → nations (Runtime module namespace reference)
- gui.server_events.event_items — IMPORTS → operator (Runtime module namespace reference)
- gui.server_events.event_items — IMPORTS → time (Runtime module namespace reference)
- gui.server_events.event_items — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:51Z | runtime_introspection | Read-only REPL inventory: 700 symbols and 676 relationships.
