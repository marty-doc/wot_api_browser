# frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange runtime API

- Module: frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:53Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "attribute_count": 8, 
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
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vStatsVO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/stats_exchange.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/stats_exchange.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.DynamicVehicleStatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/stats_exchange.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_KEYS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "static"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_KEYS.getSortingKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_KEYS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "static"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EPIC_BATTLE_TEAM_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "attribute_count": 6, 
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
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vStatsVO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_stats_exchange.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_stats_exchange.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.EpicStatsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_stats_exchange.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleStatisticDataControllerMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta.as_updateEpicPlayerStatsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleStatisticDataControllerMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta.as_updateEpicVehiclesStatsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineBattleStatisticDataControllerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleStatisticDataControllerMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_stats_exchange.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController._FrontlineStatisticsDataController__onPlayerStatsUpdated

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_stats_exchange.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController._createExchangeBroker

- Kind: method
- Signature: (self, exchangeCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exchangeCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_stats_exchange.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController._createExchangeCollector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_stats_exchange.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_stats_exchange.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.as_setFragsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_stats_exchange.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.as_updateVehiclesStatsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_stats_exchange.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_stats_exchange.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "flags", 
      "vInfoVO", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_stats_exchange.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_stats_exchange.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_stats_exchange.FrontlineStatisticsDataController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_stats_exchange.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "exchangeCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/stats_exchange/__init__.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

- 2026-12-17T12:01:53Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 34 relationships.
