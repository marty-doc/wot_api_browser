# gui.game_control.relogin_controller runtime API

- Module: gui.game_control.relogin_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:08Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.game_control.relogin_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "IReloginController", 
    "IStatisticsCollector", 
    "ReloginController", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging"
  ]
}

### gui.game_control.relogin_controller.IReloginController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "doRelogin", 
    "isActive"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.relogin_controller.IReloginController.doRelogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.IReloginController"
}

### gui.game_control.relogin_controller.IReloginController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.relogin_controller.IReloginController"
}

### gui.game_control.relogin_controller.IStatisticsCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "fini", 
    "getSessionData", 
    "getStatistics", 
    "init", 
    "needCollectSessionData", 
    "needCollectSystemData", 
    "noteHangarLoadingState", 
    "noteLastArenaData", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.relogin_controller.IStatisticsCollector.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector"
}

### gui.game_control.relogin_controller.IStatisticsCollector.getSessionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector"
}

### gui.game_control.relogin_controller.IStatisticsCollector.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector"
}

### gui.game_control.relogin_controller.IStatisticsCollector.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector"
}

### gui.game_control.relogin_controller.IStatisticsCollector.needCollectSessionData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector"
}

### gui.game_control.relogin_controller.IStatisticsCollector.needCollectSystemData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector"
}

### gui.game_control.relogin_controller.IStatisticsCollector.noteHangarLoadingState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector"
}

### gui.game_control.relogin_controller.IStatisticsCollector.noteLastArenaData

- Kind: method
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector"
}

### gui.game_control.relogin_controller.IStatisticsCollector.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector"
}

### gui.game_control.relogin_controller.IStatisticsCollector.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector"
}

### gui.game_control.relogin_controller.IStatisticsCollector.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector"
}

### gui.game_control.relogin_controller.IStatisticsCollector.update

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector"
}

### gui.game_control.relogin_controller.ReloginController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ReloginController__clearReloginChain", 
    "_ReloginController__onReloginStopped", 
    "doRelogin", 
    "fini", 
    "isActive", 
    "statsCollector"
  ], 
  "bases": [
    "skeletons.gui.game_control.IReloginController"
  ]
}

### gui.game_control.relogin_controller.ReloginController._ReloginController__clearReloginChain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.ReloginController"
}

### gui.game_control.relogin_controller.ReloginController._ReloginController__onReloginStopped

- Kind: method
- Signature: (self, isCompleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.ReloginController"
}

### gui.game_control.relogin_controller.ReloginController.doRelogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.ReloginController"
}

### gui.game_control.relogin_controller.ReloginController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.ReloginController"
}

### gui.game_control.relogin_controller.ReloginController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.relogin_controller.ReloginController"
}

### gui.game_control.relogin_controller._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.relogin_controller.IReloginController — DECLARES_METHOD → gui.game_control.relogin_controller.IReloginController.doRelogin (Runtime class dictionary)
- gui.game_control.relogin_controller.IReloginController — DECLARES_PROPERTY → gui.game_control.relogin_controller.IReloginController.isActive (Runtime property descriptor)
- gui.game_control.relogin_controller.IReloginController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.relogin_controller.IStatisticsCollector — DECLARES_METHOD → gui.game_control.relogin_controller.IStatisticsCollector.fini (Runtime class dictionary)
- gui.game_control.relogin_controller.IStatisticsCollector — DECLARES_METHOD → gui.game_control.relogin_controller.IStatisticsCollector.getSessionData (Runtime class dictionary)
- gui.game_control.relogin_controller.IStatisticsCollector — DECLARES_METHOD → gui.game_control.relogin_controller.IStatisticsCollector.getStatistics (Runtime class dictionary)
- gui.game_control.relogin_controller.IStatisticsCollector — DECLARES_METHOD → gui.game_control.relogin_controller.IStatisticsCollector.init (Runtime class dictionary)
- gui.game_control.relogin_controller.IStatisticsCollector — DECLARES_METHOD → gui.game_control.relogin_controller.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- gui.game_control.relogin_controller.IStatisticsCollector — DECLARES_METHOD → gui.game_control.relogin_controller.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- gui.game_control.relogin_controller.IStatisticsCollector — DECLARES_METHOD → gui.game_control.relogin_controller.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- gui.game_control.relogin_controller.IStatisticsCollector — DECLARES_METHOD → gui.game_control.relogin_controller.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- gui.game_control.relogin_controller.IStatisticsCollector — DECLARES_METHOD → gui.game_control.relogin_controller.IStatisticsCollector.reset (Runtime class dictionary)
- gui.game_control.relogin_controller.IStatisticsCollector — DECLARES_METHOD → gui.game_control.relogin_controller.IStatisticsCollector.start (Runtime class dictionary)
- gui.game_control.relogin_controller.IStatisticsCollector — DECLARES_METHOD → gui.game_control.relogin_controller.IStatisticsCollector.stop (Runtime class dictionary)
- gui.game_control.relogin_controller.IStatisticsCollector — DECLARES_PROPERTY → gui.game_control.relogin_controller.IStatisticsCollector.update (Runtime property descriptor)
- gui.game_control.relogin_controller.IStatisticsCollector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.relogin_controller.ReloginController — DECLARES_METHOD → gui.game_control.relogin_controller.ReloginController._ReloginController__clearReloginChain (Runtime class dictionary)
- gui.game_control.relogin_controller.ReloginController — DECLARES_METHOD → gui.game_control.relogin_controller.ReloginController._ReloginController__onReloginStopped (Runtime class dictionary)
- gui.game_control.relogin_controller.ReloginController — DECLARES_METHOD → gui.game_control.relogin_controller.ReloginController.doRelogin (Runtime class dictionary)
- gui.game_control.relogin_controller.ReloginController — DECLARES_METHOD → gui.game_control.relogin_controller.ReloginController.fini (Runtime class dictionary)
- gui.game_control.relogin_controller.ReloginController — DECLARES_PROPERTY → gui.game_control.relogin_controller.ReloginController.isActive (Runtime property descriptor)
- gui.game_control.relogin_controller.ReloginController — INHERITS → skeletons.gui.game_control.IReloginController (Runtime class __bases__)
- gui.game_control.relogin_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.relogin_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.relogin_controller — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:52Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 25 relationships.
