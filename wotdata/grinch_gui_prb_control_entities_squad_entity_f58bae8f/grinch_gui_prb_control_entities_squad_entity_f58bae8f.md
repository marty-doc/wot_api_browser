# grinch.gui.prb_control.entities.squad.entity runtime API

- Module: grinch.gui.prb_control.entities.squad.entity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:40Z
- Symbols: 186
- Resources: 0

## Runtime symbols

### grinch.gui.prb_control.entities.squad.entity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "FUNCTIONAL_FLAG", 
    "GrinchSquadActionsValidator", 
    "GrinchSquadEntity", 
    "GrinchSquadEntryPoint", 
    "GrinchSquadScheduler", 
    "GrinchVehiclesWatcher", 
    "IEventsCache", 
    "IGrinchController", 
    "ILobbyContext", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "RECENT_PRB_STORAGE", 
    "SELECTOR_BATTLE_TYPES", 
    "SelectResult", 
    "SquadEntity", 
    "SquadEntryPoint", 
    "SquadRestrictionsMixin", 
    "absolute_import", 
    "account_helpers", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_eventDispatcher", 
    "selectorUtils", 
    "showHangar", 
    "storage_getter"
  ]
}

### grinch.gui.prb_control.entities.squad.entity.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_createSlotsValidator", 
    "_createStateValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator"
  ]
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator._createSlotsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator"
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator"
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator"
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_createActionsValidator", 
    "_createScheduler", 
    "_onInventoryVehiclesUpdated", 
    "_onServerSettingChanged", 
    "_onUnitMemberVehiclesChanged", 
    "_vehicleStateCondition", 
    "canInvite", 
    "doAction", 
    "doBattleQueue", 
    "doSelectAction", 
    "eventsCache", 
    "fini", 
    "getConfirmDialogMeta", 
    "getQueueType", 
    "grinchCtrl", 
    "init", 
    "loadHangar", 
    "lobbyContext", 
    "setReserve", 
    "squadRestrictions", 
    "storage", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unit_onUnitVehicleChanged", 
    "unit_onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntity", 
    "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin"
  ]
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity._createScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity._onInventoryVehiclesUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity._onServerSettingChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity._onUnitMemberVehiclesChanged

- Kind: method
- Signature: (self, accoundDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity._vehicleStateCondition

- Kind: method
- Signature: (self, v)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.canInvite

- Kind: method
- Signature: (self, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.doBattleQueue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.loadHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.setReserve

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.squadRestrictions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.unit_onUnitPlayerRemoved

- Kind: method
- Signature: (self, playerID, playerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.unit_onUnitPlayerRoleChanged

- Kind: method
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.unit_onUnitVehicleChanged

- Kind: method
- Signature: (self, dbID, vehInvID, vehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.unit_onUnitVehiclesChanged

- Kind: method
- Signature: (self, dbID, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_doCreate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntryPoint"
  ]
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntryPoint._doCreate

- Kind: method
- Signature: (self, unitMgr, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntryPoint"
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_GrinchSquadScheduler__grinchCtrl", 
    "_doLeave"
  ], 
  "bases": [
    "grinch.gui.prb_control.entities.pre_queue.scheduler.GrinchScheduler"
  ]
}

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadScheduler._doLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadScheduler"
}

### grinch.gui.prb_control.entities.squad.entity.GrinchVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getUnsuitableVehicles", 
    "itemsCache", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

### grinch.gui.prb_control.entities.squad.entity.GrinchVehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchVehiclesWatcher"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache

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

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

### grinch.gui.prb_control.entities.squad.entity.IGrinchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.prb_control.entities.squad.entity.IGrinchController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IGrinchController"
}

### grinch.gui.prb_control.entities.squad.entity.IGrinchController.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IGrinchController"
}

### grinch.gui.prb_control.entities.squad.entity.IGrinchController.getSquadConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IGrinchController"
}

### grinch.gui.prb_control.entities.squad.entity.IGrinchController.getStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IGrinchController"
}

### grinch.gui.prb_control.entities.squad.entity.IGrinchController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IGrinchController"
}

### grinch.gui.prb_control.entities.squad.entity.IGrinchController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IGrinchController"
}

### grinch.gui.prb_control.entities.squad.entity.IGrinchController.isEventPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IGrinchController"
}

### grinch.gui.prb_control.entities.squad.entity.IGrinchController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IGrinchController"
}

### grinch.gui.prb_control.entities.squad.entity.IGrinchController.prbHintManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IGrinchController"
}

### grinch.gui.prb_control.entities.squad.entity.IGrinchController.selectMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IGrinchController"
}

### grinch.gui.prb_control.entities.squad.entity.IGrinchController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IGrinchController"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext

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

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### grinch.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "GRINCH", 
    "GRINCH_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.prb_control.entities.squad.entity.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.prb_control.entities.squad.entity.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.QUEUE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.prb_control.entities.squad.entity.RECENT_PRB_STORAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.gui.prb_control.entities.squad.entity.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "GRINCH", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.prb_control.entities.squad.entity.SelectResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SelectResult(isProcessed, newEntry)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isProcessed", 
    "newEntry"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### grinch.gui.prb_control.entities.squad.entity.SelectResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SelectResult"
}

### grinch.gui.prb_control.entities.squad.entity.SelectResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SelectResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SelectResult"
}

### grinch.gui.prb_control.entities.squad.entity.SelectResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SelectResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SelectResult"
}

### grinch.gui.prb_control.entities.squad.entity.SelectResult.isProcessed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SelectResult"
}

### grinch.gui.prb_control.entities.squad.entity.SelectResult.newEntry

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SelectResult"
}

### grinch.gui.prb_control.entities.squad.entity.SquadEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_SquadEntity__appLoader", 
    "_SquadEntity__clearCustomVehicleStates", 
    "_SquadEntity__resourceSplitter", 
    "_SquadEntity__showDefaultDialog", 
    "_buildPermissions", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_showUnitActionNames", 
    "_updateVehicleState", 
    "_vehicleStateCondition", 
    "canKeepMode", 
    "doSelectAction", 
    "fini", 
    "getSquadLevelBounds", 
    "hasLockedState", 
    "init", 
    "invalidateVehicleStates", 
    "isBalancedSquadEnabled", 
    "loadHangar", 
    "rejoin", 
    "setVehicle", 
    "showDialog", 
    "unit_onUnitRosterChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntity"
  ]
}

### grinch.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__resourceSplitter

- Kind: method
- Signature: (self, resourceStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__showDefaultDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.SquadEntity._buildPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.SquadEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.SquadEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.SquadEntity._showUnitActionNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.SquadEntity._updateVehicleState

- Kind: method
- Signature: (self, vehicle, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.SquadEntity._vehicleStateCondition

- Kind: method
- Signature: (self, v)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.SquadEntity.canKeepMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.SquadEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.SquadEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.SquadEntity.getSquadLevelBounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.SquadEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.SquadEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.SquadEntity.invalidateVehicleStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.SquadEntity.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.SquadEntity.loadHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.SquadEntity.rejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.SquadEntity.setVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.SquadEntity.showDialog

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.SquadEntity.unit_onUnitRosterChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

### grinch.gui.prb_control.entities.squad.entity.SquadEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "join", 
    "makeDefCtx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
  ]
}

### grinch.gui.prb_control.entities.squad.entity.SquadEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntryPoint"
}

### grinch.gui.prb_control.entities.squad.entity.SquadEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntryPoint"
}

### grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_createSquadRestrictionsProvider", 
    "finiRestrictedRoleDataProvider", 
    "hasSlotForVehicle", 
    "initRestrictedRoleDataProvider", 
    "isSquadRestrictionValid", 
    "isVehicleSuitableForSquad", 
    "squadRestrictions"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin._createSquadRestrictionsProvider

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin"
}

### grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.finiRestrictedRoleDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin"
}

### grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.hasSlotForVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin"
}

### grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.initRestrictedRoleDataProvider

- Kind: method
- Signature: (self, unit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin"
}

### grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.isSquadRestrictionValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin"
}

### grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.isVehicleSuitableForSquad

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin"
}

### grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.squadRestrictions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin"
}

### grinch.gui.prb_control.entities.squad.entity.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### grinch.gui.prb_control.entities.squad.entity.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

### grinch.gui.prb_control.entities.squad.entity.showHangar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.prb_control.entities.squad.entity.storage_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.prb_control.entities.squad.entity.FUNCTIONAL_FLAG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.FUNCTIONAL_FLAG — INHERITS → gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator._createStateValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator — INHERITS → gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity._createActionsValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity._createScheduler (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity._onInventoryVehiclesUpdated (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity._onServerSettingChanged (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity._onUnitMemberVehiclesChanged (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity._vehicleStateCondition (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.canInvite (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.doAction (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.doBattleQueue (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.doSelectAction (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.fini (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.getConfirmDialogMeta (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.getQueueType (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.init (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.loadHangar (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.setReserve (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity — DECLARES_PROPERTY → grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.squadRestrictions (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity — INHERITS → gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity — INHERITS → gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntryPoint — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntryPoint._doCreate (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntryPoint — INHERITS → gui.prb_control.entities.base.squad.entity.SquadEntryPoint (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadScheduler — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.GrinchSquadScheduler._doLeave (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadScheduler — INHERITS → grinch.gui.prb_control.entities.pre_queue.scheduler.GrinchScheduler (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.GrinchVehiclesWatcher — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.GrinchVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.clear (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.fini (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getActionEntities (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getActions (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getActiveQuests (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getAffectedAction (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getAllEvents (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getAllQuests (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getBattleQuests (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getBoosterAction (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getCompensation (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getCurrentEvents (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getDailyQuests (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getEconomicsAction (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getEvents (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getFutureEvents (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getGroups (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getHiddenQuests (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getItemAction (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getMotiveQuests (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getPersonalMissions (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getPremiumQuests (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getProgressiveReward (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getQuestByID (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getQuests (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getRankedQuests (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getRentAction (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.init (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.start (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.stop (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IEventsCache.update (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_PROPERTY → grinch.gui.prb_control.entities.squad.entity.IEventsCache.dailyQuests (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_PROPERTY → grinch.gui.prb_control.entities.squad.entity.IEventsCache.isStarted (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_PROPERTY → grinch.gui.prb_control.entities.squad.entity.IEventsCache.prefetcher (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_PROPERTY → grinch.gui.prb_control.entities.squad.entity.IEventsCache.questsProgress (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_PROPERTY → grinch.gui.prb_control.entities.squad.entity.IEventsCache.waitForSync (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IGrinchController.getConfig (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IGrinchController.selectMode (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IGrinchController — DECLARES_PROPERTY → grinch.gui.prb_control.entities.squad.entity.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.entity.IGrinchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.clear (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getBattlesCount (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getCredentials (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getGuiCtx (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getPeripheryName (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getRegionCode (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getServerSettings (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.isAccountComplete (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.setAccountComplete (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.setCredentials (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.setServerSettings (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.update (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_PROPERTY → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.collectUiStats (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_PROPERTY → grinch.gui.prb_control.entities.squad.entity.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.PREBATTLE_TYPE — INHERITS → constants.PREBATTLE_TYPE (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.PREBATTLE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.QUEUE_TYPE — INHERITS → constants.QUEUE_TYPE (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.QUEUE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.SELECTOR_BATTLE_TYPES — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.SELECTOR_BATTLE_TYPES — INHERITS → gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.SelectResult — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SelectResult._asdict (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SelectResult — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SelectResult._make (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SelectResult — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SelectResult._replace (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SelectResult — DECLARES_PROPERTY → grinch.gui.prb_control.entities.squad.entity.SelectResult.isProcessed (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.entity.SelectResult — DECLARES_PROPERTY → grinch.gui.prb_control.entities.squad.entity.SelectResult.newEntry (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.entity.SelectResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__resourceSplitter (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__showDefaultDialog (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadEntity._buildPermissions (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadEntity._createActionsHandler (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadEntity._createActionsValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadEntity._updateVehicleState (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadEntity._vehicleStateCondition (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadEntity.canKeepMode (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadEntity.doSelectAction (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadEntity.fini (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadEntity.getSquadLevelBounds (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadEntity.hasLockedState (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadEntity.init (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadEntity.invalidateVehicleStates (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadEntity.isBalancedSquadEnabled (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadEntity.loadHangar (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadEntity.rejoin (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadEntity.setVehicle (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadEntity.showDialog (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_PROPERTY → grinch.gui.prb_control.entities.squad.entity.SquadEntity._showUnitActionNames (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity — INHERITS → gui.prb_control.entities.base.unit.entity.UnitEntity (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.SquadEntryPoint — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadEntryPoint.join (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntryPoint — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadEntryPoint.makeDefCtx (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntryPoint — INHERITS → gui.prb_control.entities.base.unit.entity.UnitEntryPoint (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin._createSquadRestrictionsProvider (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.finiRestrictedRoleDataProvider (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.hasSlotForVehicle (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.initRestrictedRoleDataProvider (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.isSquadRestrictionValid (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.isVehicleSuitableForSquad (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin — DECLARES_PROPERTY → grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.squadRestrictions (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.storage_getter — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- grinch.gui.prb_control.entities.squad.entity — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- grinch.gui.prb_control.entities.squad.entity — IMPORTS → account_helpers (Runtime module namespace reference)
- grinch.gui.prb_control.entities.squad.entity — IMPORTS → gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- grinch.gui.prb_control.entities.squad.entity — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:09Z | runtime_introspection | Read-only REPL inventory: 186 symbols and 192 relationships.
- 2026-12-13T12:18:40Z | runtime_introspection | Read-only REPL inventory: 186 symbols and 192 relationships.
