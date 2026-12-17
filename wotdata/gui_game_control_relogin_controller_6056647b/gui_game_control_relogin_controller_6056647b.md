# gui.game_control.relogin_controller runtime API

- Module: gui.game_control.relogin_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:48Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.game_control.relogin_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "attribute_count": 2, 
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
  "owner_class": "gui.game_control.relogin_controller.IReloginController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "onStoppedHandler", 
      "extraChainSteps"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 12, 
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
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.relogin_controller.IStatisticsCollector.getSessionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.relogin_controller.IStatisticsCollector.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "andStop"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.relogin_controller.IStatisticsCollector.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.relogin_controller.IStatisticsCollector.needCollectSessionData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.relogin_controller.IStatisticsCollector.needCollectSystemData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.relogin_controller.IStatisticsCollector.noteHangarLoadingState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "initialState", 
      "showSummaryNow"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.relogin_controller.IStatisticsCollector.noteLastArenaData

- Kind: method
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "arenaTypeID", 
      "arenaUniqueID", 
      "arenaTeam", 
      "randomEvents", 
      "blArenaPeriod"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.relogin_controller.IStatisticsCollector.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.relogin_controller.IStatisticsCollector.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.relogin_controller.IStatisticsCollector.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.IStatisticsCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/helpers/statistics.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 6, 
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
  "owner_class": "gui.game_control.relogin_controller.ReloginController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/relogin_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.relogin_controller.ReloginController._ReloginController__onReloginStopped

- Kind: method
- Signature: (self, isCompleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.ReloginController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCompleted"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/relogin_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.relogin_controller.ReloginController.doRelogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.ReloginController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "onStoppedHandler", 
      "extraChainSteps"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/relogin_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.relogin_controller.ReloginController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.relogin_controller.ReloginController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/relogin_controller.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

- 2026-12-17T12:08:48Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 25 relationships.
