# gui.server_events.cond_formatters.bonus runtime API

- Module: gui.server_events.cond_formatters.bonus
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:49Z
- Symbols: 156
- Resources: 0

## Runtime symbols

### gui.server_events.cond_formatters.bonus

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_RESULTS_KEYS", 
    "BattlesCountFormatter", 
    "CONDITION_ICON", 
    "CumulativableFormatter", 
    "DEFAULT_GROUP_BY_KEY", 
    "FORMATTER_IDS", 
    "FormattableField", 
    "GROUP_BY_FORMATTERS_DATA", 
    "IEventsCache", 
    "IItemsCache", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "MISSIONS_ALIASES", 
    "MissionFormatter", 
    "MissionsBattleConditionsFormatter", 
    "MissionsBonusConditionsFormatter", 
    "MissionsVehicleListFormatter", 
    "POSSIBLE_BATTLE_RESUTLS_KEYS", 
    "QUESTS", 
    "VehiclesDamageFormatter", 
    "VehiclesKillFormatter", 
    "VehiclesStunFormatter", 
    "ZERO_COUNT", 
    "_CumulativableFormatter", 
    "_CumulativeResultFormatter", 
    "_CumulativeSumFormatter", 
    "_VehicleCumulativeFormatter", 
    "_VehicleDamageCumulativeFormatter", 
    "_VehicleKillsCumulativeFormatter", 
    "_VehicleStunCumulativeFormatter", 
    "dependency", 
    "formatters", 
    "i18n", 
    "packDescriptionField", 
    "packMissionClassProgress", 
    "packMissionLevelProgress", 
    "packMissionNationProgress", 
    "packMissionVehicleProgress"
  ]
}

### gui.server_events.cond_formatters.bonus.BattlesCountFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDescription", 
    "_getIconKey"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.bonus._CumulativeResultFormatter"
  ]
}

### gui.server_events.cond_formatters.bonus.BattlesCountFormatter._getDescription

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.BattlesCountFormatter"
}

### gui.server_events.cond_formatters.bonus.BattlesCountFormatter._getIconKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.BattlesCountFormatter"
}

### gui.server_events.cond_formatters.bonus.CONDITION_ICON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "ASSIST", 
    "ASSIST_RADIO", 
    "ASSIST_STUN", 
    "ASSIST_STUN_DURATION", 
    "ASSIST_STUN_MULTY", 
    "ASSIST_TRACK", 
    "AWARD", 
    "BARREL_MARK", 
    "BASE_CAPTURE", 
    "BASE_DEF", 
    "BATTLES", 
    "CREDITS", 
    "DAMAGE", 
    "DAMAGE_BLOCK", 
    "DISCOVER", 
    "EXPERIENCE", 
    "FIRE", 
    "FOLDER", 
    "GET_DAMAGE", 
    "GET_HIT", 
    "HIT", 
    "HURT_1SHOT", 
    "HURT_VEHICLES", 
    "IMPROVE", 
    "KILL_1SHOT", 
    "KILL_VEHICLES", 
    "MAIN_REPEAT", 
    "MASTER", 
    "METERS", 
    "MODULE_CRIT", 
    "PREPARATION", 
    "PRESTIGE_POINTS", 
    "RAM", 
    "RANK_UP", 
    "SAVE_HP", 
    "SEC_ALIVE", 
    "SURVIVE", 
    "TIMES_GET_DAMAGE", 
    "TOP", 
    "WIN"
  ], 
  "bases": []
}

### gui.server_events.cond_formatters.bonus.CumulativableFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_formatByGroup", 
    "formatByGroup", 
    "getGroupByValue"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionFormatter"
  ]
}

### gui.server_events.cond_formatters.bonus.CumulativableFormatter._formatByGroup

- Kind: method
- Signature: (cls, condition, groupByKey, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.CumulativableFormatter"
}

### gui.server_events.cond_formatters.bonus.CumulativableFormatter.formatByGroup

- Kind: method
- Signature: (cls, condition, groupByKey, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.CumulativableFormatter"
}

### gui.server_events.cond_formatters.bonus.CumulativableFormatter.getGroupByValue

- Kind: method
- Signature: (cls, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.CumulativableFormatter"
}

### gui.server_events.cond_formatters.bonus.DEFAULT_GROUP_BY_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### gui.server_events.cond_formatters.bonus.FORMATTER_IDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "COMPLEX", 
    "COMPLEX_RELATION", 
    "CUMULATIVE", 
    "DESCRIPTION", 
    "RELATION", 
    "SIMPLE_TITLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.cond_formatters.bonus.FormattableField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

FormattableField(formatterID, args)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "args", 
    "formatterID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.server_events.cond_formatters.bonus.FormattableField._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.FormattableField"
}

### gui.server_events.cond_formatters.bonus.FormattableField._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new FormattableField object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.FormattableField"
}

### gui.server_events.cond_formatters.bonus.FormattableField._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new FormattableField object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.FormattableField"
}

### gui.server_events.cond_formatters.bonus.FormattableField.args

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.bonus.FormattableField"
}

### gui.server_events.cond_formatters.bonus.FormattableField.formatterID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.bonus.FormattableField"
}

### gui.server_events.cond_formatters.bonus.IEventsCache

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

### gui.server_events.cond_formatters.bonus.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

### gui.server_events.cond_formatters.bonus.IItemsCache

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

### gui.server_events.cond_formatters.bonus.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.bonus.IItemsCache"
}

### gui.server_events.cond_formatters.bonus.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IItemsCache"
}

### gui.server_events.cond_formatters.bonus.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IItemsCache"
}

### gui.server_events.cond_formatters.bonus.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.bonus.IItemsCache"
}

### gui.server_events.cond_formatters.bonus.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IItemsCache"
}

### gui.server_events.cond_formatters.bonus.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.IItemsCache"
}

### gui.server_events.cond_formatters.bonus.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.bonus.IItemsCache"
}

### gui.server_events.cond_formatters.bonus.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.cond_formatters.bonus.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.cond_formatters.bonus.MISSIONS_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ACHIEVEMENT_RENDERER", 
    "ALTERNATIVE_CONDITIONS_SEPARATOR", 
    "ANG_GROUP_BIG_LINKAGE", 
    "ANG_GROUP_DETAILED_LINKAGE", 
    "ANG_GROUP_LINKAGE", 
    "BATTLE_CONDITION", 
    "BATTLE_CONDITION_SMALL", 
    "CUMULATIVE", 
    "GROUPBY_LEVEL_RENDERER", 
    "GROUPBY_NATION_RENDERER", 
    "GROUPBY_VEHICLE_RENDERER", 
    "GROUPBY_VEH_TYPE_RENDERER", 
    "MINIMIZED_BATTLE_CONDITION", 
    "MINIMIZED_TOKEN_CONDITION", 
    "MISSION_RENDERER_WIDTH_LARGE", 
    "MISSION_RENDERER_WIDTH_SMALL", 
    "MISSION_RENDERER_WIDTH_SWITCH", 
    "NONE", 
    "OR_CONDITIONS_SEPARATOR", 
    "TOKENS_GROUP_BIG_LINKAGE", 
    "TOKEN_CONDITION", 
    "VEHICLE_ITEM_RENDERER", 
    "VEHICLE_TYPE_RENDERER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.cond_formatters.bonus.MissionFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getDescription", 
    "_getIconKey", 
    "_getTitle", 
    "_packGui", 
    "getDescription", 
    "getTitle"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionFormatter"
  ]
}

### gui.server_events.cond_formatters.bonus.MissionFormatter._getDescription

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionFormatter"
}

### gui.server_events.cond_formatters.bonus.MissionFormatter._getIconKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionFormatter"
}

### gui.server_events.cond_formatters.bonus.MissionFormatter._getTitle

- Kind: method
- Signature: (cls, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionFormatter"
}

### gui.server_events.cond_formatters.bonus.MissionFormatter._packGui

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionFormatter"
}

### gui.server_events.cond_formatters.bonus.MissionFormatter.getDescription

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionFormatter"
}

### gui.server_events.cond_formatters.bonus.MissionFormatter.getTitle

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionFormatter"
}

### gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getFormattedField", 
    "_packCondition", 
    "_packConditions", 
    "format", 
    "getConditionFormatter"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionsFormatter"
  ]
}

### gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter._getFormattedField

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter"
}

### gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter._packCondition

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter"
}

### gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter._packConditions

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter"
}

### gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter.format

- Kind: method
- Signature: (self, conditions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter"
}

### gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter.getConditionFormatter

- Kind: method
- Signature: (self, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter"
}

### gui.server_events.cond_formatters.bonus.MissionsBonusConditionsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter"
  ]
}

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_MissionsVehicleListFormatter__makeVehicleVO", 
    "_format", 
    "_formatClassesEnumeration", 
    "_formatData", 
    "_getConditionClassesList", 
    "_getConditionData", 
    "_getConditionLevelsList", 
    "_getConditionNationsList", 
    "_getDescription", 
    "_getLabelKey", 
    "_getTitle", 
    "_getTitleKey", 
    "_packGui"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.MissionFormatter"
  ]
}

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._MissionsVehicleListFormatter__makeVehicleVO

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter"
}

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._format

- Kind: method
- Signature: (self, condition, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter"
}

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._formatClassesEnumeration

- Kind: method
- Signature: (cls, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter"
}

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._formatData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter"
}

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getConditionClassesList

- Kind: method
- Signature: (self, classNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter"
}

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getConditionData

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter"
}

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getConditionLevelsList

- Kind: method
- Signature: (self, levelNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter"
}

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getConditionNationsList

- Kind: method
- Signature: (self, nationIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter"
}

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getDescription

- Kind: method
- Signature: (cls, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter"
}

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getLabelKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter"
}

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getTitle

- Kind: method
- Signature: (cls, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter"
}

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getTitleKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter"
}

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._packGui

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter"
}

### gui.server_events.cond_formatters.bonus.QUESTS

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

### gui.server_events.cond_formatters.bonus.QUESTS.getActionDescription

- Kind: method
- Signature: (cls, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.QUESTS"
}

### gui.server_events.cond_formatters.bonus.QUESTS.getAddBottomVehType

- Kind: method
- Signature: (cls, alliance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.QUESTS"
}

### gui.server_events.cond_formatters.bonus.QUESTS.getBonusName

- Kind: method
- Signature: (cls, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.QUESTS"
}

### gui.server_events.cond_formatters.bonus.QUESTS.getDetailsDossier

- Kind: method
- Signature: (cls, battleTypeName, keyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.QUESTS"
}

### gui.server_events.cond_formatters.bonus.QUESTS.getTokenTitle

- Kind: method
- Signature: (cls, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.QUESTS"
}

### gui.server_events.cond_formatters.bonus.VehiclesDamageFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "UTILITY_DAMAGE_TAGS", 
    "_getIconKey", 
    "_getTitleKey"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter"
  ]
}

### gui.server_events.cond_formatters.bonus.VehiclesDamageFormatter._getIconKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.VehiclesDamageFormatter"
}

### gui.server_events.cond_formatters.bonus.VehiclesDamageFormatter._getTitleKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.VehiclesDamageFormatter"
}

### gui.server_events.cond_formatters.bonus.VehiclesKillFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getIconKey", 
    "_getTitleKey"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter"
  ]
}

### gui.server_events.cond_formatters.bonus.VehiclesKillFormatter._getIconKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.VehiclesKillFormatter"
}

### gui.server_events.cond_formatters.bonus.VehiclesKillFormatter._getTitleKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.VehiclesKillFormatter"
}

### gui.server_events.cond_formatters.bonus.VehiclesStunFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getIconKey", 
    "_getTitleKey"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter"
  ]
}

### gui.server_events.cond_formatters.bonus.VehiclesStunFormatter._getIconKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.VehiclesStunFormatter"
}

### gui.server_events.cond_formatters.bonus.VehiclesStunFormatter._getTitleKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus.VehiclesStunFormatter"
}

### gui.server_events.cond_formatters.bonus.ZERO_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.server_events.cond_formatters.bonus._CumulativableFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CumulativableFormatter__eventsCache", 
    "_cumulativeFormat", 
    "_format", 
    "_getComplexTitle", 
    "_getProgressData", 
    "_getTitle", 
    "_groupedByFormat"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.MissionFormatter", 
    "gui.server_events.cond_formatters.formatters.CumulativableFormatter"
  ]
}

### gui.server_events.cond_formatters.bonus._CumulativableFormatter._cumulativeFormat

- Kind: method
- Signature: (self, condition, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus._CumulativableFormatter"
}

### gui.server_events.cond_formatters.bonus._CumulativableFormatter._format

- Kind: method
- Signature: (self, condition, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus._CumulativableFormatter"
}

### gui.server_events.cond_formatters.bonus._CumulativableFormatter._getComplexTitle

- Kind: method
- Signature: (cls, current, total)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus._CumulativableFormatter"
}

### gui.server_events.cond_formatters.bonus._CumulativableFormatter._getProgressData

- Kind: method
- Signature: (self, condition, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus._CumulativableFormatter"
}

### gui.server_events.cond_formatters.bonus._CumulativableFormatter._getTitle

- Kind: method
- Signature: (cls, current, total)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus._CumulativableFormatter"
}

### gui.server_events.cond_formatters.bonus._CumulativableFormatter._groupedByFormat

- Kind: method
- Signature: (self, condition, event, progressData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus._CumulativableFormatter"
}

### gui.server_events.cond_formatters.bonus._CumulativeResultFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDescription", 
    "_getIconKey", 
    "_packGui"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.bonus._CumulativableFormatter"
  ]
}

### gui.server_events.cond_formatters.bonus._CumulativeResultFormatter._getDescription

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus._CumulativeResultFormatter"
}

### gui.server_events.cond_formatters.bonus._CumulativeResultFormatter._getIconKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus._CumulativeResultFormatter"
}

### gui.server_events.cond_formatters.bonus._CumulativeResultFormatter._packGui

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus._CumulativeResultFormatter"
}

### gui.server_events.cond_formatters.bonus._CumulativeSumFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_CumulativeSumFormatter__eventsCache", 
    "_getDescription", 
    "_packGui"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.bonus._CumulativableFormatter"
  ]
}

### gui.server_events.cond_formatters.bonus._CumulativeSumFormatter._getDescription

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus._CumulativeSumFormatter"
}

### gui.server_events.cond_formatters.bonus._CumulativeSumFormatter._packGui

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus._CumulativeSumFormatter"
}

### gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_cumulativeFormat", 
    "_getConditionTitle", 
    "_groupedByFormat"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.bonus._CumulativableFormatter", 
    "gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter"
  ]
}

### gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter._cumulativeFormat

- Kind: method
- Signature: (self, condition, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter"
}

### gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter._getConditionTitle

- Kind: method
- Signature: (cls, condition, current, total)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter"
}

### gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter._groupedByFormat

- Kind: method
- Signature: (self, condition, event, progressData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter"
}

### gui.server_events.cond_formatters.bonus._VehicleDamageCumulativeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter", 
    "gui.server_events.cond_formatters.postbattle.VehiclesDamageFormatter"
  ]
}

### gui.server_events.cond_formatters.bonus._VehicleKillsCumulativeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter", 
    "gui.server_events.cond_formatters.postbattle.VehiclesKillFormatter"
  ]
}

### gui.server_events.cond_formatters.bonus._VehicleStunCumulativeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getLabelKey"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter", 
    "gui.server_events.cond_formatters.postbattle.VehiclesStunFormatter"
  ]
}

### gui.server_events.cond_formatters.bonus._VehicleStunCumulativeFormatter._getLabelKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.bonus._VehicleStunCumulativeFormatter"
}

### gui.server_events.cond_formatters.bonus.packDescriptionField

- Kind: function
- Signature: (description)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.cond_formatters.bonus.packMissionClassProgress

- Kind: function
- Signature: (groupByKey, current, total)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.cond_formatters.bonus.packMissionLevelProgress

- Kind: function
- Signature: (groupByKey, current, total)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.cond_formatters.bonus.packMissionNationProgress

- Kind: function
- Signature: (groupByKey, current, total)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.cond_formatters.bonus.packMissionVehicleProgress

- Kind: function
- Signature: (groupByKey, current, total)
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

- gui.server_events.cond_formatters.bonus.BattlesCountFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.BattlesCountFormatter._getDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.BattlesCountFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.BattlesCountFormatter._getIconKey (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.BattlesCountFormatter — INHERITS → gui.server_events.cond_formatters.bonus._CumulativeResultFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.CumulativableFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.CumulativableFormatter._formatByGroup (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.CumulativableFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.CumulativableFormatter.formatByGroup (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.CumulativableFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.CumulativableFormatter.getGroupByValue (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.CumulativableFormatter — INHERITS → gui.server_events.cond_formatters.formatters.ConditionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.FORMATTER_IDS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.FormattableField — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.FormattableField._asdict (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.FormattableField — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.FormattableField._make (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.FormattableField — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.FormattableField._replace (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.FormattableField — DECLARES_PROPERTY → gui.server_events.cond_formatters.bonus.FormattableField.args (Runtime property descriptor)
- gui.server_events.cond_formatters.bonus.FormattableField — DECLARES_PROPERTY → gui.server_events.cond_formatters.bonus.FormattableField.formatterID (Runtime property descriptor)
- gui.server_events.cond_formatters.bonus.FormattableField — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.clear (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.fini (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getActions (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getEvents (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getGroups (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.init (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.start (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.stop (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IEventsCache.update (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_PROPERTY → gui.server_events.cond_formatters.bonus.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_PROPERTY → gui.server_events.cond_formatters.bonus.IEventsCache.isStarted (Runtime property descriptor)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_PROPERTY → gui.server_events.cond_formatters.bonus.IEventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_PROPERTY → gui.server_events.cond_formatters.bonus.IEventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.cond_formatters.bonus.IEventsCache — DECLARES_PROPERTY → gui.server_events.cond_formatters.bonus.IEventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.cond_formatters.bonus.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.IItemsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IItemsCache.fini (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IItemsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IItemsCache.init (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IItemsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IItemsCache — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.IItemsCache.update (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IItemsCache — DECLARES_PROPERTY → gui.server_events.cond_formatters.bonus.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.server_events.cond_formatters.bonus.IItemsCache — DECLARES_PROPERTY → gui.server_events.cond_formatters.bonus.IItemsCache.items (Runtime property descriptor)
- gui.server_events.cond_formatters.bonus.IItemsCache — DECLARES_PROPERTY → gui.server_events.cond_formatters.bonus.IItemsCache.waitForSync (Runtime property descriptor)
- gui.server_events.cond_formatters.bonus.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.MISSIONS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.MissionFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.MissionFormatter._getDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.MissionFormatter._getIconKey (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.MissionFormatter._getTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.MissionFormatter._packGui (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.MissionFormatter.getDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.MissionFormatter.getTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionFormatter — INHERITS → gui.server_events.cond_formatters.formatters.ConditionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter._getFormattedField (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter._packCondition (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter._packConditions (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter.getConditionFormatter (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter — INHERITS → gui.server_events.cond_formatters.formatters.ConditionsFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.MissionsBonusConditionsFormatter — INHERITS → gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._MissionsVehicleListFormatter__makeVehicleVO (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._format (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._formatClassesEnumeration (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._formatData (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getConditionClassesList (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getConditionData (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getConditionLevelsList (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getConditionNationsList (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getLabelKey (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getTitleKey (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._packGui (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter — INHERITS → gui.server_events.cond_formatters.formatters.MissionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.QUESTS — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.QUESTS.getActionDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.QUESTS — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.QUESTS — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.QUESTS.getBonusName (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.QUESTS — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.QUESTS — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.QUESTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.VehiclesDamageFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.VehiclesDamageFormatter._getIconKey (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.VehiclesDamageFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.VehiclesDamageFormatter._getTitleKey (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.VehiclesDamageFormatter — INHERITS → gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.VehiclesKillFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.VehiclesKillFormatter._getIconKey (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.VehiclesKillFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.VehiclesKillFormatter._getTitleKey (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.VehiclesKillFormatter — INHERITS → gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.VehiclesStunFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.VehiclesStunFormatter._getIconKey (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.VehiclesStunFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus.VehiclesStunFormatter._getTitleKey (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.VehiclesStunFormatter — INHERITS → gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus._CumulativableFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus._CumulativableFormatter._cumulativeFormat (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._CumulativableFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus._CumulativableFormatter._format (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._CumulativableFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus._CumulativableFormatter._getComplexTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._CumulativableFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus._CumulativableFormatter._getProgressData (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._CumulativableFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus._CumulativableFormatter._getTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._CumulativableFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus._CumulativableFormatter._groupedByFormat (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._CumulativableFormatter — INHERITS → gui.server_events.cond_formatters.formatters.CumulativableFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus._CumulativableFormatter — INHERITS → gui.server_events.cond_formatters.formatters.MissionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus._CumulativeResultFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus._CumulativeResultFormatter._getDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._CumulativeResultFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus._CumulativeResultFormatter._getIconKey (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._CumulativeResultFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus._CumulativeResultFormatter._packGui (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._CumulativeResultFormatter — INHERITS → gui.server_events.cond_formatters.bonus._CumulativableFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus._CumulativeSumFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus._CumulativeSumFormatter._getDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._CumulativeSumFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus._CumulativeSumFormatter._packGui (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._CumulativeSumFormatter — INHERITS → gui.server_events.cond_formatters.bonus._CumulativableFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter._cumulativeFormat (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter._getConditionTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter._groupedByFormat (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter — INHERITS → gui.server_events.cond_formatters.bonus._CumulativableFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter — INHERITS → gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus._VehicleDamageCumulativeFormatter — INHERITS → gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus._VehicleDamageCumulativeFormatter — INHERITS → gui.server_events.cond_formatters.postbattle.VehiclesDamageFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus._VehicleKillsCumulativeFormatter — INHERITS → gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus._VehicleKillsCumulativeFormatter — INHERITS → gui.server_events.cond_formatters.postbattle.VehiclesKillFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus._VehicleStunCumulativeFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.bonus._VehicleStunCumulativeFormatter._getLabelKey (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._VehicleStunCumulativeFormatter — INHERITS → gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus._VehicleStunCumulativeFormatter — INHERITS → gui.server_events.cond_formatters.postbattle.VehiclesStunFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus — IMPORTS → gui.server_events.formatters (Runtime module namespace reference)
- gui.server_events.cond_formatters.bonus — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.server_events.cond_formatters.bonus — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:49Z | runtime_introspection | Read-only REPL inventory: 156 symbols and 153 relationships.
