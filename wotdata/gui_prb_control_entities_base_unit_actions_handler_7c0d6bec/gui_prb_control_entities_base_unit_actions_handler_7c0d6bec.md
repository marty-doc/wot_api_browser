# gui.prb_control.entities.base.unit.actions_handler runtime API

- Module: gui.prb_control.entities.base.unit.actions_handler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:47Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.unit.actions_handler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AbstractActionsHandler", 
    "AutoSearchUnitCtx", 
    "BattleQueueUnitCtx", 
    "DialogsInterface", 
    "FUNCTIONAL_FLAG", 
    "LOG_DEBUG", 
    "PREBATTLE_TYPE", 
    "UnitActionsHandler", 
    "await_callback", 
    "checkVehicleAmmoFull", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "rally_dialog_meta", 
    "typing", 
    "weakref", 
    "wg_async"
  ]
}

### gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_sendBattleQueueRequest", 
    "clear", 
    "execute", 
    "executeFini", 
    "executeInit", 
    "executeRestore", 
    "exitFromQueue", 
    "setPlayerInfoChanged", 
    "setPlayersChanged", 
    "setUnitChanged", 
    "showGUI"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler._sendBattleQueueRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
}

### gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
}

### gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
}

### gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.executeFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
}

### gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.executeInit

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
}

### gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.executeRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
}

### gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.exitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
}

### gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.setPlayerInfoChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
}

### gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.setPlayersChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
}

### gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.setUnitChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
}

### gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.showGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
}

### gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_AutoSearchUnitCtx__action", 
    "_AutoSearchUnitCtx__vehTypes", 
    "getAction", 
    "getActionName", 
    "getRequestType", 
    "getVehTypes", 
    "isRequestToStart"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx.getAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx"
}

### gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx.getActionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx"
}

### gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx"
}

### gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx.getVehTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx"
}

### gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx.isRequestToStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx"
}

### gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BattleQueueUnitCtx__isActionStartBattle", 
    "getDemoArenaTypeID", 
    "getGamePlayMask", 
    "getRequestType", 
    "mmData", 
    "selectVehInvID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx"
  ]
}

### gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx.getDemoArenaTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx"
}

### gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx.getGamePlayMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx"
}

### gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx"
}

### gui.prb_control.entities.base.unit.actions_handler.FUNCTIONAL_FLAG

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

### gui.prb_control.entities.base.unit.actions_handler.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.base.unit.actions_handler.PREBATTLE_TYPE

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

### gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_canDoAutoSearch", 
    "execute", 
    "executeFini", 
    "executeInit"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
  ]
}

### gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler._canDoAutoSearch

- Kind: method
- Signature: (self, unit, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler"
}

### gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler.execute

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler"
}

### gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler.executeFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler"
}

### gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler.executeInit

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler"
}

### gui.prb_control.entities.base.unit.actions_handler.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.base.unit.actions_handler.checkVehicleAmmoFull

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.base.unit.actions_handler.g_currentVehicle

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

### gui.prb_control.entities.base.unit.actions_handler.g_eventDispatcher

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

### gui.prb_control.entities.base.unit.actions_handler.wg_async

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

- gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler._sendBattleQueueRequest (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.clear (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.execute (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.executeFini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.executeInit (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.executeRestore (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.setPlayerInfoChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.setPlayersChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.setUnitChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.showGUI (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx.getAction (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx.getActionName (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx.getVehTypes (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx.isRequestToStart (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx.getDemoArenaTypeID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx.getGamePlayMask (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_handler.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler._canDoAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler.execute (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler.executeFini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler — DECLARES_METHOD → gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler.executeInit (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler — INHERITS → gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_handler — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.entities.base.unit.actions_handler — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.base.unit.actions_handler — IMPORTS → gui.DialogsInterface (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.actions_handler — IMPORTS → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.actions_handler — IMPORTS → typing (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.actions_handler — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:47Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 34 relationships.
