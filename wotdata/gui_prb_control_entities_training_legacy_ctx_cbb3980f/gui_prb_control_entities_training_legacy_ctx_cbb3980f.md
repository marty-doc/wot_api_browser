# gui.prb_control.entities.training.legacy.ctx runtime API

- Module: gui.prb_control.entities.training.legacy.ctx
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:59Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.training.legacy.ctx

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ChangeArenaGuiCtx", 
    "ChangeArenaVoipCtx", 
    "JoinLegacyCtx", 
    "JoinTrainingCtx", 
    "LegacyRequestCtx", 
    "OBSERVER_VEH_INVENTORY_ID", 
    "PREBATTLE_TYPE", 
    "ReprInjector", 
    "SetPlayerObserverStateCtx", 
    "SetPlayerStateCtx", 
    "TeamSettingsCtx", 
    "TrainingSettingsCtx", 
    "_FUNCTIONAL_FLAG", 
    "_REQUEST_TYPE", 
    "prb_getters", 
    "prb_settings"
  ]
}

### gui.prb_control.entities.training.legacy.ctx.ChangeArenaGuiCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.prb_control.entities.training.legacy.ctx.ChangeArenaGuiCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.ChangeArenaGuiCtx"
}

### gui.prb_control.entities.training.legacy.ctx.ChangeArenaVoipCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ChangeArenaVoipCtx__channels", 
    "getChannels", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.prb_control.entities.training.legacy.ctx.ChangeArenaVoipCtx.getChannels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.ChangeArenaVoipCtx"
}

### gui.prb_control.entities.training.legacy.ctx.ChangeArenaVoipCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.ChangeArenaVoipCtx"
}

### gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_JoinLegacyCtx__prbClusterId", 
    "_JoinLegacyCtx__prbID", 
    "getBonusType", 
    "getID", 
    "getPrbClusterId", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx.getBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx"
}

### gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx"
}

### gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx.getPrbClusterId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx"
}

### gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx"
}

### gui.prb_control.entities.training.legacy.ctx.JoinTrainingCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx"
  ]
}

### gui.prb_control.entities.training.legacy.ctx.LegacyRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getPrbTypeName"
  ], 
  "bases": [
    "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
  ]
}

### gui.prb_control.entities.training.legacy.ctx.LegacyRequestCtx.getPrbTypeName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.LegacyRequestCtx"
}

### gui.prb_control.entities.training.legacy.ctx.OBSERVER_VEH_INVENTORY_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.prb_control.entities.training.legacy.ctx.PREBATTLE_TYPE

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

### gui.prb_control.entities.training.legacy.ctx.ReprInjector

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

### gui.prb_control.entities.training.legacy.ctx.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.ReprInjector"
}

### gui.prb_control.entities.training.legacy.ctx.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.ReprInjector"
}

### gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_SetPlayerObserverStateCtx__isObserver", 
    "doVehicleValidation", 
    "getRequestType", 
    "getVehicleInventoryID", 
    "isObserver"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx"
  ]
}

### gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx.doVehicleValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx"
}

### gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx"
}

### gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx.getVehicleInventoryID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx"
}

### gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx.isObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx"
}

### gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_SetPlayerStateCtx__errorString", 
    "_SetPlayerStateCtx__isInitial", 
    "_SetPlayerStateCtx__isReadyState", 
    "doVehicleValidation", 
    "getLastErrorString", 
    "getRequestType", 
    "getVehicleInventoryID", 
    "isInitial", 
    "isReadyState", 
    "onResponseReceived", 
    "setErrorString", 
    "silently"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.doVehicleValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx"
}

### gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.getLastErrorString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx"
}

### gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx"
}

### gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.getVehicleInventoryID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx"
}

### gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.isInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx"
}

### gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.isReadyState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx"
}

### gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.onResponseReceived

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx"
}

### gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.setErrorString

- Kind: method
- Signature: (self, errorString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx"
}

### gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_TeamSettingsCtx__comment", 
    "_TeamSettingsCtx__isOpened", 
    "_isRequestToCreate", 
    "areSettingsChanged", 
    "getComment", 
    "getRequestType", 
    "isCommentChanged", 
    "isOpened", 
    "isOpenedChanged", 
    "setComment", 
    "setOpened"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.areSettingsChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx"
}

### gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.getComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx"
}

### gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx"
}

### gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.isCommentChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx"
}

### gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.isOpened

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx"
}

### gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.isOpenedChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx"
}

### gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.setComment

- Kind: method
- Signature: (self, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx"
}

### gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.setOpened

- Kind: method
- Signature: (self, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx"
}

### gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_TrainingSettingsCtx__arenaTypeID", 
    "_TrainingSettingsCtx__isDevBattle", 
    "_TrainingSettingsCtx__roundLen", 
    "areSettingsChanged", 
    "fetch", 
    "getArenaTypeID", 
    "getRoundLen", 
    "isArenaTypeIDChanged", 
    "isDevBattle", 
    "isRoundLenChanged", 
    "setArenaTypeID", 
    "setRoundLen"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
  ]
}

### gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.areSettingsChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx"
}

### gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.fetch

- Kind: method
- Signature: (cls, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx"
}

### gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.getArenaTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx"
}

### gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.getRoundLen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx"
}

### gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.isArenaTypeIDChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx"
}

### gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.isDevBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx"
}

### gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.isRoundLenChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx"
}

### gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.setArenaTypeID

- Kind: method
- Signature: (self, arenaTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx"
}

### gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.setRoundLen

- Kind: method
- Signature: (self, roundLen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx"
}

### gui.prb_control.entities.training.legacy.ctx._FUNCTIONAL_FLAG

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

### gui.prb_control.entities.training.legacy.ctx._REQUEST_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.training.legacy.ctx.ChangeArenaGuiCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.ChangeArenaGuiCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.ChangeArenaGuiCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.ctx.ChangeArenaVoipCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.ChangeArenaVoipCtx.getChannels (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.ChangeArenaVoipCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.ChangeArenaVoipCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.ChangeArenaVoipCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx.getBonusType (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx.getPrbClusterId (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.JoinLegacyCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.ctx.JoinTrainingCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.ctx.LegacyRequestCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.LegacyRequestCtx.getPrbTypeName (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.LegacyRequestCtx — INHERITS → gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.ctx.ReprInjector — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.ReprInjector — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx.doVehicleValidation (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx.isObserver (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerObserverStateCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.doVehicleValidation (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.getLastErrorString (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.isInitial (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.isReadyState (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.onResponseReceived (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx.setErrorString (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.SetPlayerStateCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.areSettingsChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.getComment (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.isCommentChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.isOpened (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.isOpenedChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.setComment (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx.setOpened (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TeamSettingsCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.areSettingsChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.fetch (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.getArenaTypeID (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.getRoundLen (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.isArenaTypeIDChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.isRoundLenChanged (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.setArenaTypeID (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.setRoundLen (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx — DECLARES_PROPERTY → gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx.isDevBattle (Runtime property descriptor)
- gui.prb_control.entities.training.legacy.ctx.TrainingSettingsCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.ctx._FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.ctx._REQUEST_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.ctx — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.entities.training.legacy.ctx — IMPORTS → gui.prb_control.settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:59Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 53 relationships.
