# gui.battle_results.components.maps_training runtime API

- Module: gui.battle_results.components.maps_training
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:38Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### gui.battle_results.components.maps_training

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "AccountProgressBlock", 
    "BATTLE_STATS_ICONS", 
    "BATTLE_STATS_KILLS", 
    "BATTLE_STATS_RESULT_FIELDS", 
    "BattleDurationItem", 
    "BattleGoalsBlock", 
    "DoneValueItem", 
    "GeometryIdItem", 
    "IMapsTrainingController", 
    "MAX_SCENARIO_PROGRESS", 
    "MTProgressMixin", 
    "RewardsBlock", 
    "ScenarioProgressBlock", 
    "StatsBlock", 
    "TeamItem", 
    "VehicleBlock", 
    "WasDoneItem", 
    "_BG_FOLDER_PATH", 
    "_BG_IMAGE_FORMAT", 
    "_IMAGES_FOLDER_PATH", 
    "_STAT_FIELD_NAMES", 
    "_STAT_ICON_PATH", 
    "_STAT_ICON_TOOLTIP_PATH", 
    "_logger", 
    "base", 
    "dependency", 
    "getMapsTrainingAwards", 
    "getNonQuestBonuses", 
    "logging", 
    "parseTypeID"
  ]
}

### gui.battle_results.components.maps_training.AccountProgressBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.maps_training.AccountProgressBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.AccountProgressBlock"
}

### gui.battle_results.components.maps_training.BATTLE_STATS_KILLS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_results.components.maps_training.BattleDurationItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.maps_training.BattleDurationItem._convert

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.BattleDurationItem"
}

### gui.battle_results.components.maps_training.BattleGoalsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.maps_training.BattleGoalsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.BattleGoalsBlock"
}

### gui.battle_results.components.maps_training.DoneValueItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.maps_training.DoneValueItem._convert

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.DoneValueItem"
}

### gui.battle_results.components.maps_training.GeometryIdItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.maps_training.GeometryIdItem._convert

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.GeometryIdItem"
}

### gui.battle_results.components.maps_training.IMapsTrainingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "getConfig", 
    "getPageCtx", 
    "getSelectedMap", 
    "getSelectedTeam", 
    "getSelectedVehicle", 
    "isMapsTrainingEnabled", 
    "isMapsTrainingPrbActive", 
    "isValid", 
    "onEnter", 
    "onExit", 
    "onUpdated", 
    "preferences", 
    "requestInitialDataFromServer", 
    "reset", 
    "selectMapsTrainingMode", 
    "selectRandomMode", 
    "setExitSoundState", 
    "setSelectedMap", 
    "setSelectedTeam", 
    "setSelectedVehicle", 
    "showMapsTrainingQueue", 
    "updateSelectedVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.battle_results.components.maps_training.IMapsTrainingController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

### gui.battle_results.components.maps_training.IMapsTrainingController.getPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

### gui.battle_results.components.maps_training.IMapsTrainingController.getSelectedMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

### gui.battle_results.components.maps_training.IMapsTrainingController.getSelectedTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

### gui.battle_results.components.maps_training.IMapsTrainingController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

### gui.battle_results.components.maps_training.IMapsTrainingController.isMapsTrainingEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

### gui.battle_results.components.maps_training.IMapsTrainingController.isMapsTrainingPrbActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

### gui.battle_results.components.maps_training.IMapsTrainingController.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

### gui.battle_results.components.maps_training.IMapsTrainingController.onEnter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

### gui.battle_results.components.maps_training.IMapsTrainingController.onExit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

### gui.battle_results.components.maps_training.IMapsTrainingController.preferences

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

### gui.battle_results.components.maps_training.IMapsTrainingController.requestInitialDataFromServer

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

### gui.battle_results.components.maps_training.IMapsTrainingController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

### gui.battle_results.components.maps_training.IMapsTrainingController.selectMapsTrainingMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

### gui.battle_results.components.maps_training.IMapsTrainingController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

### gui.battle_results.components.maps_training.IMapsTrainingController.setExitSoundState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

### gui.battle_results.components.maps_training.IMapsTrainingController.setSelectedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

### gui.battle_results.components.maps_training.IMapsTrainingController.setSelectedTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

### gui.battle_results.components.maps_training.IMapsTrainingController.setSelectedVehicle

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

### gui.battle_results.components.maps_training.IMapsTrainingController.showMapsTrainingQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

### gui.battle_results.components.maps_training.IMapsTrainingController.updateSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.IMapsTrainingController"
}

### gui.battle_results.components.maps_training.MAX_SCENARIO_PROGRESS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_results.components.maps_training.MTProgressMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getScenarioData", 
    "mapsTrainingController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.components.maps_training.MTProgressMixin._getScenarioData

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.MTProgressMixin"
}

### gui.battle_results.components.maps_training.RewardsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock", 
    "gui.battle_results.components.maps_training.MTProgressMixin"
  ]
}

### gui.battle_results.components.maps_training.RewardsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.RewardsBlock"
}

### gui.battle_results.components.maps_training.ScenarioProgressBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock", 
    "gui.battle_results.components.maps_training.MTProgressMixin"
  ]
}

### gui.battle_results.components.maps_training.ScenarioProgressBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.ScenarioProgressBlock"
}

### gui.battle_results.components.maps_training.StatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.maps_training.StatsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.StatsBlock"
}

### gui.battle_results.components.maps_training.TeamItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.maps_training.TeamItem._convert

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.TeamItem"
}

### gui.battle_results.components.maps_training.VehicleBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.maps_training.VehicleBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.VehicleBlock"
}

### gui.battle_results.components.maps_training.WasDoneItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem", 
    "gui.battle_results.components.maps_training.MTProgressMixin"
  ]
}

### gui.battle_results.components.maps_training.WasDoneItem._convert

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.maps_training.WasDoneItem"
}

### gui.battle_results.components.maps_training._BG_FOLDER_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_results.components.maps_training._BG_IMAGE_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_results.components.maps_training._IMAGES_FOLDER_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_results.components.maps_training._STAT_ICON_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_results.components.maps_training._STAT_ICON_TOOLTIP_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_results.components.maps_training._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.battle_results.components.maps_training.getMapsTrainingAwards

- Kind: function
- Signature: (mapRewards, historyBestResult, currentResult, mapComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.maps_training.getNonQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.maps_training.parseTypeID

- Kind: function
- Signature: (typeID)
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

- gui.battle_results.components.maps_training.AccountProgressBlock — DECLARES_METHOD → gui.battle_results.components.maps_training.AccountProgressBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.maps_training.AccountProgressBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.maps_training.BattleDurationItem — DECLARES_METHOD → gui.battle_results.components.maps_training.BattleDurationItem._convert (Runtime class dictionary)
- gui.battle_results.components.maps_training.BattleDurationItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.maps_training.BattleGoalsBlock — DECLARES_METHOD → gui.battle_results.components.maps_training.BattleGoalsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.maps_training.BattleGoalsBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.maps_training.DoneValueItem — DECLARES_METHOD → gui.battle_results.components.maps_training.DoneValueItem._convert (Runtime class dictionary)
- gui.battle_results.components.maps_training.DoneValueItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.maps_training.GeometryIdItem — DECLARES_METHOD → gui.battle_results.components.maps_training.GeometryIdItem._convert (Runtime class dictionary)
- gui.battle_results.components.maps_training.GeometryIdItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.maps_training.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.components.maps_training.IMapsTrainingController.getConfig (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.components.maps_training.IMapsTrainingController.getPageCtx (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.components.maps_training.IMapsTrainingController.getSelectedMap (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.components.maps_training.IMapsTrainingController.getSelectedTeam (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.components.maps_training.IMapsTrainingController.getSelectedVehicle (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.components.maps_training.IMapsTrainingController.isValid (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.components.maps_training.IMapsTrainingController.onEnter (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.components.maps_training.IMapsTrainingController.onExit (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.components.maps_training.IMapsTrainingController.requestInitialDataFromServer (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.components.maps_training.IMapsTrainingController.reset (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.components.maps_training.IMapsTrainingController.selectMapsTrainingMode (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.components.maps_training.IMapsTrainingController.selectRandomMode (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.components.maps_training.IMapsTrainingController.setExitSoundState (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.components.maps_training.IMapsTrainingController.setSelectedMap (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.components.maps_training.IMapsTrainingController.setSelectedTeam (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.components.maps_training.IMapsTrainingController.setSelectedVehicle (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.components.maps_training.IMapsTrainingController.showMapsTrainingQueue (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController — DECLARES_METHOD → gui.battle_results.components.maps_training.IMapsTrainingController.updateSelectedVehicle (Runtime class dictionary)
- gui.battle_results.components.maps_training.IMapsTrainingController — DECLARES_PROPERTY → gui.battle_results.components.maps_training.IMapsTrainingController.isMapsTrainingEnabled (Runtime property descriptor)
- gui.battle_results.components.maps_training.IMapsTrainingController — DECLARES_PROPERTY → gui.battle_results.components.maps_training.IMapsTrainingController.isMapsTrainingPrbActive (Runtime property descriptor)
- gui.battle_results.components.maps_training.IMapsTrainingController — DECLARES_PROPERTY → gui.battle_results.components.maps_training.IMapsTrainingController.preferences (Runtime property descriptor)
- gui.battle_results.components.maps_training.IMapsTrainingController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_results.components.maps_training.MTProgressMixin — DECLARES_METHOD → gui.battle_results.components.maps_training.MTProgressMixin._getScenarioData (Runtime class dictionary)
- gui.battle_results.components.maps_training.MTProgressMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.maps_training.RewardsBlock — DECLARES_METHOD → gui.battle_results.components.maps_training.RewardsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.maps_training.RewardsBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.maps_training.RewardsBlock — INHERITS → gui.battle_results.components.maps_training.MTProgressMixin (Runtime class __bases__)
- gui.battle_results.components.maps_training.ScenarioProgressBlock — DECLARES_METHOD → gui.battle_results.components.maps_training.ScenarioProgressBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.maps_training.ScenarioProgressBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.maps_training.ScenarioProgressBlock — INHERITS → gui.battle_results.components.maps_training.MTProgressMixin (Runtime class __bases__)
- gui.battle_results.components.maps_training.StatsBlock — DECLARES_METHOD → gui.battle_results.components.maps_training.StatsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.maps_training.StatsBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.maps_training.TeamItem — DECLARES_METHOD → gui.battle_results.components.maps_training.TeamItem._convert (Runtime class dictionary)
- gui.battle_results.components.maps_training.TeamItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.maps_training.VehicleBlock — DECLARES_METHOD → gui.battle_results.components.maps_training.VehicleBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.maps_training.VehicleBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.maps_training.WasDoneItem — DECLARES_METHOD → gui.battle_results.components.maps_training.WasDoneItem._convert (Runtime class dictionary)
- gui.battle_results.components.maps_training.WasDoneItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.maps_training.WasDoneItem — INHERITS → gui.battle_results.components.maps_training.MTProgressMixin (Runtime class __bases__)
- gui.battle_results.components.maps_training — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_results.components.maps_training — IMPORTS → gui.battle_results.components.base (Runtime module namespace reference)
- gui.battle_results.components.maps_training — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_results.components.maps_training — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:38Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 53 relationships.
