# gui.prb_control.entities.event.squad.entity runtime API

- Module: gui.prb_control.entities.event.squad.entity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:53Z
- Symbols: 83
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.event.squad.entity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BigWorld", 
    "DialogsInterface", 
    "EventBattleSquadActionsHandler", 
    "EventBattleSquadActionsValidator", 
    "EventBattleSquadEntity", 
    "EventBattleSquadEntryPoint", 
    "EventSquadScheduler", 
    "EventSquadSettingsCtx", 
    "FUNCTIONAL_FLAG", 
    "IEventBattlesController", 
    "LOG_DEBUG", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "ReprInjector", 
    "SetReadyUnitCtx", 
    "SetVehicleUnitCtx", 
    "SquadEntity", 
    "SquadEntryPoint", 
    "SquadSettingsCtx", 
    "dependency", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "getPlayerDatabaseID", 
    "prb_settings", 
    "prequeue_storage_getter", 
    "rally_dialog_meta", 
    "vehicleAmmoCheck"
  ]
}

### gui.prb_control.entities.event.squad.entity.EventBattleSquadActionsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
  ]
}

### gui.prb_control.entities.event.squad.entity.EventBattleSquadActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createSlotsValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator"
  ]
}

### gui.prb_control.entities.event.squad.entity.EventBattleSquadActionsValidator._createSlotsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadActionsValidator"
}

### gui.prb_control.entities.event.squad.entity.EventBattleSquadActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadActionsValidator"
}

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_EventBattleSquadEntity__eventBattlesCtrl", 
    "_EventBattleSquadEntity__showDialog", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_goToHangar", 
    "_showUnitActionNames", 
    "fini", 
    "getConfirmDialogMeta", 
    "getLeaderEventEnqueueData", 
    "getQueueType", 
    "init", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntity"
  ]
}

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity._EventBattleSquadEntity__showDialog

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity"
}

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity"
}

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity"
}

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity._createScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity"
}

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity._goToHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity"
}

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity._showUnitActionNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity"
}

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity"
}

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity"
}

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity.getLeaderEventEnqueueData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity"
}

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity"
}

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity"
}

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity.togglePlayerReadyAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity"
}

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_doCreate", 
    "makeDefCtx", 
    "setKeepCurrentView"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntryPoint"
  ]
}

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint._doCreate

- Kind: method
- Signature: (self, unitMgr, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint"
}

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint"
}

### gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint.setKeepCurrentView

- Kind: method
- Signature: (self, keepCurrentView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint"
}

### gui.prb_control.entities.event.squad.entity.EventSquadScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_doLeave", 
    "_doSelect", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler"
  ]
}

### gui.prb_control.entities.event.squad.entity.EventSquadScheduler._doLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventSquadScheduler"
}

### gui.prb_control.entities.event.squad.entity.EventSquadScheduler._doSelect

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventSquadScheduler"
}

### gui.prb_control.entities.event.squad.entity.EventSquadScheduler.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventSquadScheduler"
}

### gui.prb_control.entities.event.squad.entity.EventSquadSettingsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_keepCurrentView", 
    "getKeepCurrentView"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx"
  ]
}

### gui.prb_control.entities.event.squad.entity.EventSquadSettingsCtx.getKeepCurrentView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.EventSquadSettingsCtx"
}

### gui.prb_control.entities.event.squad.entity.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.prb_control.entities.event.squad.entity.IEventBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getConfig", 
    "isAvailable", 
    "isEnabled", 
    "isFrozen", 
    "onPrimeTimeStatusUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.prb_control.entities.event.squad.entity.IEventBattlesController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.IEventBattlesController"
}

### gui.prb_control.entities.event.squad.entity.IEventBattlesController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.IEventBattlesController"
}

### gui.prb_control.entities.event.squad.entity.IEventBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.IEventBattlesController"
}

### gui.prb_control.entities.event.squad.entity.IEventBattlesController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.IEventBattlesController"
}

### gui.prb_control.entities.event.squad.entity.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.event.squad.entity.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.event.squad.entity.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.prb_control.entities.event.squad.entity.QUEUE_TYPE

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

### gui.prb_control.entities.event.squad.entity.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.event.squad.entity.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.ReprInjector"
}

### gui.prb_control.entities.event.squad.entity.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.ReprInjector"
}

### gui.prb_control.entities.event.squad.entity.SetReadyUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_SetReadyUnitCtx__isReady", 
    "getRequestType", 
    "isReady", 
    "resetVehicle"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.prb_control.entities.event.squad.entity.SetReadyUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SetReadyUnitCtx"
}

### gui.prb_control.entities.event.squad.entity.SetReadyUnitCtx.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SetReadyUnitCtx"
}

### gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_SetVehicleUnitCtx__vehInvID", 
    "_SetVehicleUnitCtx__vehTypeCD", 
    "getRequestType", 
    "getVehInvID", 
    "getVehTypeCD", 
    "setReady"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx"
}

### gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx.getVehInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx"
}

### gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx.getVehTypeCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx"
}

### gui.prb_control.entities.event.squad.entity.SquadEntity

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

### gui.prb_control.entities.event.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

### gui.prb_control.entities.event.squad.entity.SquadEntity._SquadEntity__resourceSplitter

- Kind: method
- Signature: (self, resourceStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

### gui.prb_control.entities.event.squad.entity.SquadEntity._SquadEntity__showDefaultDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

### gui.prb_control.entities.event.squad.entity.SquadEntity._buildPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

### gui.prb_control.entities.event.squad.entity.SquadEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

### gui.prb_control.entities.event.squad.entity.SquadEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

### gui.prb_control.entities.event.squad.entity.SquadEntity._showUnitActionNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

### gui.prb_control.entities.event.squad.entity.SquadEntity._updateVehicleState

- Kind: method
- Signature: (self, vehicle, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

### gui.prb_control.entities.event.squad.entity.SquadEntity._vehicleStateCondition

- Kind: method
- Signature: (self, v)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

### gui.prb_control.entities.event.squad.entity.SquadEntity.canKeepMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

### gui.prb_control.entities.event.squad.entity.SquadEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

### gui.prb_control.entities.event.squad.entity.SquadEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

### gui.prb_control.entities.event.squad.entity.SquadEntity.getSquadLevelBounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

### gui.prb_control.entities.event.squad.entity.SquadEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

### gui.prb_control.entities.event.squad.entity.SquadEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

### gui.prb_control.entities.event.squad.entity.SquadEntity.invalidateVehicleStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

### gui.prb_control.entities.event.squad.entity.SquadEntity.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

### gui.prb_control.entities.event.squad.entity.SquadEntity.loadHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

### gui.prb_control.entities.event.squad.entity.SquadEntity.rejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

### gui.prb_control.entities.event.squad.entity.SquadEntity.setVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

### gui.prb_control.entities.event.squad.entity.SquadEntity.showDialog

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

### gui.prb_control.entities.event.squad.entity.SquadEntity.unit_onUnitRosterChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntity"
}

### gui.prb_control.entities.event.squad.entity.SquadEntryPoint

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

### gui.prb_control.entities.event.squad.entity.SquadEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntryPoint"
}

### gui.prb_control.entities.event.squad.entity.SquadEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadEntryPoint"
}

### gui.prb_control.entities.event.squad.entity.SquadSettingsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_SquadSettingsCtx__accountsToInvite", 
    "getAccountsToInvite", 
    "getID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.prb_control.entities.event.squad.entity.SquadSettingsCtx.getAccountsToInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadSettingsCtx"
}

### gui.prb_control.entities.event.squad.entity.SquadSettingsCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadSettingsCtx"
}

### gui.prb_control.entities.event.squad.entity.SquadSettingsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.entity.SquadSettingsCtx"
}

### gui.prb_control.entities.event.squad.entity.g_currentVehicle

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

### gui.prb_control.entities.event.squad.entity.g_eventDispatcher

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

### gui.prb_control.entities.event.squad.entity.getPlayerDatabaseID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.event.squad.entity.prequeue_storage_getter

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

### gui.prb_control.entities.event.squad.entity.vehicleAmmoCheck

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

- gui.prb_control.entities.event.squad.entity.EventBattleSquadActionsHandler — INHERITS → gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadActionsValidator — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.EventBattleSquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadActionsValidator — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.EventBattleSquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadActionsValidator — INHERITS → gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity._EventBattleSquadEntity__showDialog (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity._createScheduler (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity._goToHangar (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity.getLeaderEventEnqueueData (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity.init (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity.togglePlayerReadyAction (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity — DECLARES_PROPERTY → gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity._showUnitActionNames (Runtime property descriptor)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntity — INHERITS → gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint._doCreate (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint.setKeepCurrentView (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventBattleSquadEntryPoint — INHERITS → gui.prb_control.entities.base.squad.entity.SquadEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.EventSquadScheduler — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.EventSquadScheduler._doLeave (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventSquadScheduler — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.EventSquadScheduler._doSelect (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventSquadScheduler — DECLARES_PROPERTY → gui.prb_control.entities.event.squad.entity.EventSquadScheduler.prbDispatcher (Runtime property descriptor)
- gui.prb_control.entities.event.squad.entity.EventSquadScheduler — INHERITS → gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.EventSquadSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.EventSquadSettingsCtx.getKeepCurrentView (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.EventSquadSettingsCtx — INHERITS → gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.IEventBattlesController — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.IEventBattlesController.getConfig (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.IEventBattlesController — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.IEventBattlesController.isAvailable (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.IEventBattlesController — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.IEventBattlesController.isEnabled (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.IEventBattlesController — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.IEventBattlesController.isFrozen (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.IEventBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.IEventBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.ReprInjector — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.ReprInjector — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.SetReadyUnitCtx — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SetReadyUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SetReadyUnitCtx — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SetReadyUnitCtx.isReady (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SetReadyUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx.getVehInvID (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx.getVehTypeCD (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SetVehicleUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SquadEntity._SquadEntity__resourceSplitter (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SquadEntity._SquadEntity__showDefaultDialog (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SquadEntity._buildPermissions (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SquadEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SquadEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SquadEntity._updateVehicleState (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SquadEntity._vehicleStateCondition (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SquadEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SquadEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SquadEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SquadEntity.getSquadLevelBounds (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SquadEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SquadEntity.init (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SquadEntity.invalidateVehicleStates (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SquadEntity.isBalancedSquadEnabled (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SquadEntity.loadHangar (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SquadEntity.rejoin (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SquadEntity.setVehicle (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SquadEntity.showDialog (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SquadEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntity — DECLARES_PROPERTY → gui.prb_control.entities.event.squad.entity.SquadEntity._showUnitActionNames (Runtime property descriptor)
- gui.prb_control.entities.event.squad.entity.SquadEntity — INHERITS → gui.prb_control.entities.base.unit.entity.UnitEntity (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.SquadEntryPoint — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SquadEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntryPoint — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SquadEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadEntryPoint — INHERITS → gui.prb_control.entities.base.unit.entity.UnitEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.SquadSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SquadSettingsCtx.getAccountsToInvite (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SquadSettingsCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.event.squad.entity.SquadSettingsCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.event.squad.entity.SquadSettingsCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity.prequeue_storage_getter — INHERITS → gui.prb_control.storages.storage_getter (Runtime class __bases__)
- gui.prb_control.entities.event.squad.entity — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.entities.event.squad.entity — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.event.squad.entity — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.prb_control.entities.event.squad.entity — IMPORTS → gui.DialogsInterface (Runtime module namespace reference)
- gui.prb_control.entities.event.squad.entity — IMPORTS → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta (Runtime module namespace reference)
- gui.prb_control.entities.event.squad.entity — IMPORTS → gui.prb_control.settings (Runtime module namespace reference)
- gui.prb_control.entities.event.squad.entity — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:53Z | runtime_introspection | Read-only REPL inventory: 83 symbols and 83 relationships.
