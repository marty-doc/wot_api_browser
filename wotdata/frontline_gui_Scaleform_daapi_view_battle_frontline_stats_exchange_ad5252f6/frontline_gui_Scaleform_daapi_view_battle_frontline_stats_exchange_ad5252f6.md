# frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange runtime API

- Module: frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:42Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "DynamicVehicleStatsComponent", 
    "EPIC_BATTLE_KEYS", 
    "EPIC_BATTLE_TEAM_ID", 
    "EpicStatsComponent", 
    "FrontlineBattleStatisticDataControllerMeta", 
    "FrontlineStatisticsDataController", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "broker", 
    "createExchangeBroker", 
    "logging", 
    "vehicle", 
    "vos_collections"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_chatCommand", 
    "_chatCommandFlags", 
    "_frags", 
    "_spottedStatus", 
    "addStats", 
    "clear", 
    "get", 
    "settingsCore"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent.addStats

- Kind: method
- Signature: (self, vStatsVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "HAS_RESPAWNS", 
    "PHYSICAL_SECTOR", 
    "PLAYER_GROUP", 
    "RANK", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_KEYS.getKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_KEYS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_KEYS.getSortingKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_KEYS"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_TEAM_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_hasRespawns", 
    "_lane", 
    "_rank", 
    "addStats", 
    "clear", 
    "get"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent.addStats

- Kind: method
- Signature: (self, vStatsVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setEpicVehiclesStatsS", 
    "as_updateEpicPlayerStatsS", 
    "as_updateEpicVehiclesStatsS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta.as_setEpicVehiclesStatsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta.as_updateEpicPlayerStatsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta.as_updateEpicVehiclesStatsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_FrontlineStatisticsDataController__getStatsComponentClass", 
    "_FrontlineStatisticsDataController__onPlayerStatsUpdated", 
    "_createExchangeBroker", 
    "_createExchangeCollector", 
    "_populate", 
    "as_setFragsS", 
    "as_updateVehiclesStatsS", 
    "invalidateArenaInfo", 
    "invalidateVehicleStatus", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController._FrontlineStatisticsDataController__getStatsComponentClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController._FrontlineStatisticsDataController__onPlayerStatsUpdated

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController._createExchangeBroker

- Kind: method
- Signature: (self, exchangeCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController._createExchangeCollector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.as_setFragsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.as_updateVehiclesStatsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.createExchangeBroker

- Kind: function
- Signature: (exchangeCtx)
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

- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent.addStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent.clear (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent.get (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle.VehicleStatsComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_KEYS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_KEYS.getKeys (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_KEYS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_KEYS.getSortingKeys (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_KEYS — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_TEAM_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent.addStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent.clear (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent.get (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent — INHERITS → gui.Scaleform.daapi.view.battle.classic.stats_exchange.DynamicVehicleStatsComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta.as_setEpicVehiclesStatsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta.as_updateEpicPlayerStatsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta.as_updateEpicVehiclesStatsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController._FrontlineStatisticsDataController__getStatsComponentClass (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController._FrontlineStatisticsDataController__onPlayerStatsUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController._createExchangeBroker (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController._createExchangeCollector (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.as_setFragsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.as_updateVehiclesStatsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.invalidateArenaInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.invalidateVehicleStatus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.startControl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.stopControl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController — INHERITS → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleStatisticDataControllerMeta.FrontlineBattleStatisticDataControllerMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange — IMPORTS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.broker (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange — IMPORTS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.vehicle (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange — IMPORTS → gui.battle_control.arena_info.vos_collections (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:56Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 34 relationships.
