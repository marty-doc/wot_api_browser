# uilogging.performance.battle.loggers runtime API

- Module: uilogging.performance.battle.loggers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:01Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### uilogging.performance.battle.loggers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BattleMetricsLogger", 
    "BigWorld", 
    "DEFAULT_LOGGER_NAME", 
    "Features", 
    "Groups", 
    "IStatisticsCollector", 
    "LogActions", 
    "Logger", 
    "_BaseBattleMetricsLogger", 
    "_ClientSessionLogger", 
    "_ClientSystemLogger", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getClientSessionID", 
    "iteritems", 
    "logging", 
    "noexcept", 
    "typing"
  ]
}

### uilogging.performance.battle.loggers.BattleMetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_defaultLogger", 
    "_loggers", 
    "initialize", 
    "log", 
    "statsCollector"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.performance.battle.loggers.BattleMetricsLogger.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.battle.loggers.BattleMetricsLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/performance/battle/loggers.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.performance.battle.loggers.BattleMetricsLogger.log

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.battle.loggers.BattleMetricsLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.performance.battle.loggers.DEFAULT_LOGGER_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.performance.battle.loggers.Features

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "METRICS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### uilogging.performance.battle.loggers.Groups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "SESSION", 
    "SYSTEM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### uilogging.performance.battle.loggers.IStatisticsCollector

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

### uilogging.performance.battle.loggers.IStatisticsCollector.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.battle.loggers.IStatisticsCollector", 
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

### uilogging.performance.battle.loggers.IStatisticsCollector.getSessionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.battle.loggers.IStatisticsCollector", 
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

### uilogging.performance.battle.loggers.IStatisticsCollector.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.battle.loggers.IStatisticsCollector", 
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

### uilogging.performance.battle.loggers.IStatisticsCollector.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.battle.loggers.IStatisticsCollector", 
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

### uilogging.performance.battle.loggers.IStatisticsCollector.needCollectSessionData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.battle.loggers.IStatisticsCollector", 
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

### uilogging.performance.battle.loggers.IStatisticsCollector.needCollectSystemData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.battle.loggers.IStatisticsCollector", 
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

### uilogging.performance.battle.loggers.IStatisticsCollector.noteHangarLoadingState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.battle.loggers.IStatisticsCollector", 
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

### uilogging.performance.battle.loggers.IStatisticsCollector.noteLastArenaData

- Kind: method
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.battle.loggers.IStatisticsCollector", 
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

### uilogging.performance.battle.loggers.IStatisticsCollector.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.battle.loggers.IStatisticsCollector", 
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

### uilogging.performance.battle.loggers.IStatisticsCollector.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.battle.loggers.IStatisticsCollector", 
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

### uilogging.performance.battle.loggers.IStatisticsCollector.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.battle.loggers.IStatisticsCollector", 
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

### uilogging.performance.battle.loggers.IStatisticsCollector.update

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.performance.battle.loggers.IStatisticsCollector"
}

### uilogging.performance.battle.loggers.LogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "SPACE_DONE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### uilogging.performance.battle.loggers.Logger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_core", 
    "_feature", 
    "_group", 
    "_log", 
    "_logImmediately", 
    "_logOnce", 
    "_logOnceSet", 
    "_stopAction", 
    "_suspendedActions", 
    "_timedActions", 
    "disabled", 
    "ensureSession", 
    "reset", 
    "resumeAction", 
    "startAction", 
    "suspendAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.performance.battle.loggers.Logger._log

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.battle.loggers.Logger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.performance.battle.loggers.Logger._logImmediately

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.battle.loggers.Logger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.performance.battle.loggers.Logger._logOnce

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.battle.loggers.Logger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.performance.battle.loggers.Logger._stopAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.battle.loggers.Logger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.performance.battle.loggers.Logger.disabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.performance.battle.loggers.Logger"
}

### uilogging.performance.battle.loggers.Logger.ensureSession

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.battle.loggers.Logger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.performance.battle.loggers.Logger.reset

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.battle.loggers.Logger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.performance.battle.loggers.Logger.resumeAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.battle.loggers.Logger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.performance.battle.loggers.Logger.startAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.battle.loggers.Logger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.performance.battle.loggers.Logger.suspendAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.battle.loggers.Logger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.performance.battle.loggers._BaseBattleMetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "log"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

### uilogging.performance.battle.loggers._BaseBattleMetricsLogger.log

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.battle.loggers._BaseBattleMetricsLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.performance.battle.loggers._ClientSessionLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "uilogging.performance.battle.loggers._BaseBattleMetricsLogger"
  ]
}

### uilogging.performance.battle.loggers._ClientSystemLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "uilogging.performance.battle.loggers._BaseBattleMetricsLogger"
  ]
}

### uilogging.performance.battle.loggers._logger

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

### uilogging.performance.battle.loggers.getClientSessionID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/helpers.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.performance.battle.loggers.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### uilogging.performance.battle.loggers.noexcept

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 51, 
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

- uilogging.performance.battle.loggers.BattleMetricsLogger — DECLARES_METHOD → uilogging.performance.battle.loggers.BattleMetricsLogger.initialize (Runtime class dictionary)
- uilogging.performance.battle.loggers.BattleMetricsLogger — DECLARES_METHOD → uilogging.performance.battle.loggers.BattleMetricsLogger.log (Runtime class dictionary)
- uilogging.performance.battle.loggers.BattleMetricsLogger — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.performance.battle.loggers.Features — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.performance.battle.loggers.Features — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.performance.battle.loggers.Groups — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.performance.battle.loggers.Groups — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.performance.battle.loggers.IStatisticsCollector — DECLARES_METHOD → uilogging.performance.battle.loggers.IStatisticsCollector.fini (Runtime class dictionary)
- uilogging.performance.battle.loggers.IStatisticsCollector — DECLARES_METHOD → uilogging.performance.battle.loggers.IStatisticsCollector.getSessionData (Runtime class dictionary)
- uilogging.performance.battle.loggers.IStatisticsCollector — DECLARES_METHOD → uilogging.performance.battle.loggers.IStatisticsCollector.getStatistics (Runtime class dictionary)
- uilogging.performance.battle.loggers.IStatisticsCollector — DECLARES_METHOD → uilogging.performance.battle.loggers.IStatisticsCollector.init (Runtime class dictionary)
- uilogging.performance.battle.loggers.IStatisticsCollector — DECLARES_METHOD → uilogging.performance.battle.loggers.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- uilogging.performance.battle.loggers.IStatisticsCollector — DECLARES_METHOD → uilogging.performance.battle.loggers.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- uilogging.performance.battle.loggers.IStatisticsCollector — DECLARES_METHOD → uilogging.performance.battle.loggers.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- uilogging.performance.battle.loggers.IStatisticsCollector — DECLARES_METHOD → uilogging.performance.battle.loggers.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- uilogging.performance.battle.loggers.IStatisticsCollector — DECLARES_METHOD → uilogging.performance.battle.loggers.IStatisticsCollector.reset (Runtime class dictionary)
- uilogging.performance.battle.loggers.IStatisticsCollector — DECLARES_METHOD → uilogging.performance.battle.loggers.IStatisticsCollector.start (Runtime class dictionary)
- uilogging.performance.battle.loggers.IStatisticsCollector — DECLARES_METHOD → uilogging.performance.battle.loggers.IStatisticsCollector.stop (Runtime class dictionary)
- uilogging.performance.battle.loggers.IStatisticsCollector — DECLARES_PROPERTY → uilogging.performance.battle.loggers.IStatisticsCollector.update (Runtime property descriptor)
- uilogging.performance.battle.loggers.IStatisticsCollector — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.performance.battle.loggers.LogActions — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.performance.battle.loggers.LogActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.performance.battle.loggers.Logger — DECLARES_METHOD → uilogging.performance.battle.loggers.Logger._log (Runtime class dictionary)
- uilogging.performance.battle.loggers.Logger — DECLARES_METHOD → uilogging.performance.battle.loggers.Logger._logImmediately (Runtime class dictionary)
- uilogging.performance.battle.loggers.Logger — DECLARES_METHOD → uilogging.performance.battle.loggers.Logger._logOnce (Runtime class dictionary)
- uilogging.performance.battle.loggers.Logger — DECLARES_METHOD → uilogging.performance.battle.loggers.Logger._stopAction (Runtime class dictionary)
- uilogging.performance.battle.loggers.Logger — DECLARES_METHOD → uilogging.performance.battle.loggers.Logger.ensureSession (Runtime class dictionary)
- uilogging.performance.battle.loggers.Logger — DECLARES_METHOD → uilogging.performance.battle.loggers.Logger.reset (Runtime class dictionary)
- uilogging.performance.battle.loggers.Logger — DECLARES_METHOD → uilogging.performance.battle.loggers.Logger.resumeAction (Runtime class dictionary)
- uilogging.performance.battle.loggers.Logger — DECLARES_METHOD → uilogging.performance.battle.loggers.Logger.startAction (Runtime class dictionary)
- uilogging.performance.battle.loggers.Logger — DECLARES_METHOD → uilogging.performance.battle.loggers.Logger.suspendAction (Runtime class dictionary)
- uilogging.performance.battle.loggers.Logger — DECLARES_PROPERTY → uilogging.performance.battle.loggers.Logger.disabled (Runtime property descriptor)
- uilogging.performance.battle.loggers.Logger — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.performance.battle.loggers._BaseBattleMetricsLogger — DECLARES_METHOD → uilogging.performance.battle.loggers._BaseBattleMetricsLogger.log (Runtime class dictionary)
- uilogging.performance.battle.loggers._BaseBattleMetricsLogger — INHERITS → uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.performance.battle.loggers._ClientSessionLogger — INHERITS → uilogging.performance.battle.loggers._BaseBattleMetricsLogger (Runtime class __bases__)
- uilogging.performance.battle.loggers._ClientSystemLogger — INHERITS → uilogging.performance.battle.loggers._BaseBattleMetricsLogger (Runtime class __bases__)
- uilogging.performance.battle.loggers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- uilogging.performance.battle.loggers — IMPORTS → BigWorld (Runtime module namespace reference)
- uilogging.performance.battle.loggers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- uilogging.performance.battle.loggers — IMPORTS → logging (Runtime module namespace reference)
- uilogging.performance.battle.loggers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:01Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 42 relationships.
