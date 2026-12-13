# comp7.gui.prb_control.entities.pre_queue.entity runtime API

- Module: comp7.gui.prb_control.entities.pre_queue.entity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:01Z
- Symbols: 168
- Resources: 0

## Runtime symbols

### comp7.gui.prb_control.entities.pre_queue.entity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "BigWorld", 
    "Comp7ActionsValidator", 
    "Comp7Entity", 
    "Comp7EntryPoint", 
    "Comp7Permissions", 
    "Comp7QueueCtx", 
    "Comp7Scheduler", 
    "Comp7VehiclesWatcher", 
    "Comp7ViewPresenter", 
    "FUNCTIONAL_FLAG", 
    "IComp7Controller", 
    "LOG_DEBUG", 
    "PREBATTLE_ACTION_NAME", 
    "PRE_QUEUE_JOIN_ERRORS", 
    "PreQueueEntity", 
    "PreQueueEntryPoint", 
    "PreQueueSubscriber", 
    "PrimeTimeStatus", 
    "QUEUE_TYPE", 
    "SelectResult", 
    "SoftException", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "g_prbCtrlEvents", 
    "prequeue_storage_getter", 
    "typing", 
    "vehicleAmmoCheck"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createStateValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7ActionsValidator"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7ActionsValidator"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Comp7Entity__comp7Controller", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_makeQueueCtxByAction", 
    "doSelectAction", 
    "fini", 
    "getPermissions", 
    "init", 
    "leave", 
    "queue"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._createScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity.getPermissions

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity.queue

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7EntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Comp7EntryPoint__comp7Controller", 
    "_getUnavailableStates", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7EntryPoint._getUnavailableStates

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7EntryPoint"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7EntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7EntryPoint"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Permissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Comp7Permissions__comp7Controller", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Permissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Permissions"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7QueueCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getVehicleInventoryID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.QueueCtx"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7QueueCtx.getVehicleInventoryID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7QueueCtx"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_Comp7Scheduler__checkLeave", 
    "_Comp7Scheduler__doLeave", 
    "_Comp7Scheduler__update", 
    "comp7Controller", 
    "fini", 
    "init", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler._Comp7Scheduler__checkLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler._Comp7Scheduler__doLeave

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler._Comp7Scheduler__update

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_Comp7VehiclesWatcher__comp7Ctrl", 
    "_Comp7VehiclesWatcher__itemsCache", 
    "_Comp7VehiclesWatcher__lobbyContext", 
    "_Comp7VehiclesWatcher__onServerSettingsChanged", 
    "_getAllowedVehicleTypes", 
    "_getUnsuitableVehicles", 
    "_getValidLevels", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher", 
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher._Comp7VehiclesWatcher__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher._getAllowedVehicleTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher._getValidLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Comp7ViewPresenter__app", 
    "_Comp7ViewPresenter__comp7Ctrl", 
    "_Comp7ViewPresenter__isHangarViewLoaded", 
    "_Comp7ViewPresenter__isViewShown", 
    "_Comp7ViewPresenter__onViewLoaded", 
    "_Comp7ViewPresenter__settingsCore", 
    "_Comp7ViewPresenter__showOnboarding", 
    "_Comp7ViewPresenter__showView", 
    "_Comp7ViewPresenter__showWhatsNew", 
    "_Comp7ViewPresenter__subscribe", 
    "_Comp7ViewPresenter__unsubscribe", 
    "fini", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__isHangarViewLoaded

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__isViewShown

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__onViewLoaded

- Kind: method
- Signature: (self, view, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__showOnboarding

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__showView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__showWhatsNew

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter"
}

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter"
}

### comp7.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

### comp7.gui.prb_control.entities.pre_queue.entity.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COMP7", 
    "COMP7_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.entity.PRE_QUEUE_JOIN_ERRORS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DISABLED", 
    "NOT_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_QUEUE_TIMEOUT_MSG_KEY", 
    "_createActionsValidator", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_isNeedToShowSystemMessage", 
    "_makeQueueCtxByAction", 
    "_validateParentControl", 
    "dequeue", 
    "doAction", 
    "exitFromQueue", 
    "fini", 
    "getConfirmDialogMeta", 
    "getEntityType", 
    "getPermissions", 
    "getQueueType", 
    "getRequestCtx", 
    "hasLockedState", 
    "init", 
    "isInQueue", 
    "leave", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "queue", 
    "request", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity", 
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._validateParentControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.dequeue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.exitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getRequestCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onArenaJoinFailure

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueueError

- Kind: method
- Signature: (self, queueType, errorCode, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromArena

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromQueue

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.queue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_goToEntity", 
    "create", 
    "join", 
    "makeDefCtx", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint._goToEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.subscribe

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.unsubscribe

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber"
}

### comp7.gui.prb_control.entities.pre_queue.entity.PrimeTimeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.entity.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### comp7.gui.prb_control.entities.pre_queue.entity.SelectResult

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

### comp7.gui.prb_control.entities.pre_queue.entity.SelectResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

### comp7.gui.prb_control.entities.pre_queue.entity.SelectResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SelectResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

### comp7.gui.prb_control.entities.pre_queue.entity.SelectResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SelectResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

### comp7.gui.prb_control.entities.pre_queue.entity.SelectResult.isProcessed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

### comp7.gui.prb_control.entities.pre_queue.entity.SelectResult.newEntry

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

### comp7.gui.prb_control.entities.pre_queue.entity.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.entity.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### comp7.gui.prb_control.entities.pre_queue.entity.g_eventDispatcher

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

### comp7.gui.prb_control.entities.pre_queue.entity.prequeue_storage_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.storages.storage_getter"
  ]
}

### comp7.gui.prb_control.entities.pre_queue.entity.vehicleAmmoCheck

- Kind: function
- Signature: (func)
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

- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ActionsValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7ActionsValidator._createStateValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ActionsValidator — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7ActionsValidator._createVehiclesValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ActionsValidator — INHERITS → gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._createActionsValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._createScheduler (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._doDequeue (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._doQueue (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._exitFromQueueUI (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._goToQueueUI (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._makeQueueCtxByAction (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity.doSelectAction (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity.fini (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity.getPermissions (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity.init (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity.leave (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity.queue (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7EntryPoint — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7EntryPoint._getUnavailableStates (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7EntryPoint — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7EntryPoint.select (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7EntryPoint — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Permissions — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7Permissions.canCreateSquad (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Permissions — INHERITS → gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7QueueCtx — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7QueueCtx.getVehicleInventoryID (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7QueueCtx — INHERITS → gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler._Comp7Scheduler__checkLeave (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler._Comp7Scheduler__doLeave (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler._Comp7Scheduler__update (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler.fini (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler.init (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler.prbDispatcher (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler — INHERITS → gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher._Comp7VehiclesWatcher__onServerSettingsChanged (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher._getAllowedVehicleTypes (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher._getValidLevels (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher.start (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher.stop (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__isHangarViewLoaded (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__isViewShown (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__onViewLoaded (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__showOnboarding (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__showView (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__showWhatsNew (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__subscribe (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__unsubscribe (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter.fini (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter.init (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__app (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG — INHERITS → gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.PRE_QUEUE_JOIN_ERRORS — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._createActionsValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doDequeue (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doQueue (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._exitFromQueueUI (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._goToQueueUI (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._validateParentControl (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.dequeue (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.doAction (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.exitFromQueue (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.fini (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getEntityType (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getPermissions (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getQueueType (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getRequestCtx (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.hasLockedState (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.init (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.isInQueue (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.leave (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onArenaJoinFailure (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onDequeued (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueueError (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueued (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromArena (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromQueue (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.queue (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.request (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.showGUI (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity — INHERITS → gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint._goToEntity (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.create (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.join (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.makeDefCtx (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.select (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint — INHERITS → gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.subscribe (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.unsubscribe (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.SelectResult — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.SelectResult._asdict (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.SelectResult — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.SelectResult._make (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.SelectResult — DECLARES_METHOD → comp7.gui.prb_control.entities.pre_queue.entity.SelectResult._replace (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.SelectResult — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.entity.SelectResult.isProcessed (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.SelectResult — DECLARES_PROPERTY → comp7.gui.prb_control.entities.pre_queue.entity.SelectResult.newEntry (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.SelectResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.prequeue_storage_getter — INHERITS → gui.prb_control.storages.storage_getter (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- comp7.gui.prb_control.entities.pre_queue.entity — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- comp7.gui.prb_control.entities.pre_queue.entity — IMPORTS → BigWorld (Runtime module namespace reference)
- comp7.gui.prb_control.entities.pre_queue.entity — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.prb_control.entities.pre_queue.entity — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:11Z | runtime_introspection | Read-only REPL inventory: 168 symbols and 172 relationships.
- 2026-12-13T12:16:01Z | runtime_introspection | Read-only REPL inventory: 168 symbols and 172 relationships.
