# uilogging.performance.hangar.loggers runtime API

- Module: uilogging.performance.hangar.loggers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:02Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### uilogging.performance.hangar.loggers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "DEFAULT_LOGGER_NAME", 
    "Features", 
    "Groups", 
    "HangarMetricsLogger", 
    "LogActions", 
    "Logger", 
    "_BaseHangarMetricsLogger", 
    "_HangarSpaceMetricsLogger", 
    "_HangarViewsMetricsLogger", 
    "_logger", 
    "absolute_import", 
    "createPartnerID", 
    "getClientSessionID", 
    "logging", 
    "noexcept", 
    "typing", 
    "viewitems"
  ]
}

### uilogging.performance.hangar.loggers.DEFAULT_LOGGER_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.performance.hangar.loggers.Features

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

### uilogging.performance.hangar.loggers.Groups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "SPACE", 
    "VIEWS", 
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

### uilogging.performance.hangar.loggers.HangarMetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_defaultLogger", 
    "_loggers", 
    "initialize", 
    "log"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.performance.hangar.loggers.HangarMetricsLogger.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.hangar.loggers.HangarMetricsLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/performance/hangar/loggers.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.performance.hangar.loggers.HangarMetricsLogger.log

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.hangar.loggers.HangarMetricsLogger", 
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

### uilogging.performance.hangar.loggers.LogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "SPACE_DISPOSED", 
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

### uilogging.performance.hangar.loggers.Logger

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

### uilogging.performance.hangar.loggers.Logger._log

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.hangar.loggers.Logger", 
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

### uilogging.performance.hangar.loggers.Logger._logImmediately

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.hangar.loggers.Logger", 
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

### uilogging.performance.hangar.loggers.Logger._logOnce

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.hangar.loggers.Logger", 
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

### uilogging.performance.hangar.loggers.Logger._stopAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.hangar.loggers.Logger", 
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

### uilogging.performance.hangar.loggers.Logger.disabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.performance.hangar.loggers.Logger"
}

### uilogging.performance.hangar.loggers.Logger.ensureSession

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.hangar.loggers.Logger", 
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

### uilogging.performance.hangar.loggers.Logger.reset

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.hangar.loggers.Logger", 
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

### uilogging.performance.hangar.loggers.Logger.resumeAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.hangar.loggers.Logger", 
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

### uilogging.performance.hangar.loggers.Logger.startAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.hangar.loggers.Logger", 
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

### uilogging.performance.hangar.loggers.Logger.suspendAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.hangar.loggers.Logger", 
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

### uilogging.performance.hangar.loggers._BaseHangarMetricsLogger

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

### uilogging.performance.hangar.loggers._BaseHangarMetricsLogger.log

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.hangar.loggers._BaseHangarMetricsLogger", 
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

### uilogging.performance.hangar.loggers._HangarSpaceMetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "log"
  ], 
  "bases": [
    "uilogging.performance.hangar.loggers._BaseHangarMetricsLogger"
  ]
}

### uilogging.performance.hangar.loggers._HangarSpaceMetricsLogger.log

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.hangar.loggers._HangarSpaceMetricsLogger", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "data", 
      "partnerID", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/uilogging/performance/hangar/loggers.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.performance.hangar.loggers._HangarViewsMetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "log"
  ], 
  "bases": [
    "uilogging.performance.hangar.loggers._BaseHangarMetricsLogger"
  ]
}

### uilogging.performance.hangar.loggers._HangarViewsMetricsLogger.log

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.hangar.loggers._HangarViewsMetricsLogger", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "data", 
      "partnerID", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/uilogging/performance/hangar/loggers.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.performance.hangar.loggers._logger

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

### uilogging.performance.hangar.loggers.createPartnerID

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
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.performance.hangar.loggers.getClientSessionID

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

### uilogging.performance.hangar.loggers.noexcept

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

### uilogging.performance.hangar.loggers.viewitems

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
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- uilogging.performance.hangar.loggers.Features — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.performance.hangar.loggers.Features — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.performance.hangar.loggers.Groups — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.performance.hangar.loggers.Groups — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.performance.hangar.loggers.HangarMetricsLogger — DECLARES_METHOD → uilogging.performance.hangar.loggers.HangarMetricsLogger.initialize (Runtime class dictionary)
- uilogging.performance.hangar.loggers.HangarMetricsLogger — DECLARES_METHOD → uilogging.performance.hangar.loggers.HangarMetricsLogger.log (Runtime class dictionary)
- uilogging.performance.hangar.loggers.HangarMetricsLogger — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.performance.hangar.loggers.LogActions — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.performance.hangar.loggers.LogActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.performance.hangar.loggers.Logger — DECLARES_METHOD → uilogging.performance.hangar.loggers.Logger._log (Runtime class dictionary)
- uilogging.performance.hangar.loggers.Logger — DECLARES_METHOD → uilogging.performance.hangar.loggers.Logger._logImmediately (Runtime class dictionary)
- uilogging.performance.hangar.loggers.Logger — DECLARES_METHOD → uilogging.performance.hangar.loggers.Logger._logOnce (Runtime class dictionary)
- uilogging.performance.hangar.loggers.Logger — DECLARES_METHOD → uilogging.performance.hangar.loggers.Logger._stopAction (Runtime class dictionary)
- uilogging.performance.hangar.loggers.Logger — DECLARES_METHOD → uilogging.performance.hangar.loggers.Logger.ensureSession (Runtime class dictionary)
- uilogging.performance.hangar.loggers.Logger — DECLARES_METHOD → uilogging.performance.hangar.loggers.Logger.reset (Runtime class dictionary)
- uilogging.performance.hangar.loggers.Logger — DECLARES_METHOD → uilogging.performance.hangar.loggers.Logger.resumeAction (Runtime class dictionary)
- uilogging.performance.hangar.loggers.Logger — DECLARES_METHOD → uilogging.performance.hangar.loggers.Logger.startAction (Runtime class dictionary)
- uilogging.performance.hangar.loggers.Logger — DECLARES_METHOD → uilogging.performance.hangar.loggers.Logger.suspendAction (Runtime class dictionary)
- uilogging.performance.hangar.loggers.Logger — DECLARES_PROPERTY → uilogging.performance.hangar.loggers.Logger.disabled (Runtime property descriptor)
- uilogging.performance.hangar.loggers.Logger — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.performance.hangar.loggers._BaseHangarMetricsLogger — DECLARES_METHOD → uilogging.performance.hangar.loggers._BaseHangarMetricsLogger.log (Runtime class dictionary)
- uilogging.performance.hangar.loggers._BaseHangarMetricsLogger — INHERITS → uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.performance.hangar.loggers._HangarSpaceMetricsLogger — DECLARES_METHOD → uilogging.performance.hangar.loggers._HangarSpaceMetricsLogger.log (Runtime class dictionary)
- uilogging.performance.hangar.loggers._HangarSpaceMetricsLogger — INHERITS → uilogging.performance.hangar.loggers._BaseHangarMetricsLogger (Runtime class __bases__)
- uilogging.performance.hangar.loggers._HangarViewsMetricsLogger — DECLARES_METHOD → uilogging.performance.hangar.loggers._HangarViewsMetricsLogger.log (Runtime class dictionary)
- uilogging.performance.hangar.loggers._HangarViewsMetricsLogger — INHERITS → uilogging.performance.hangar.loggers._BaseHangarMetricsLogger (Runtime class __bases__)
- uilogging.performance.hangar.loggers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- uilogging.performance.hangar.loggers — IMPORTS → BigWorld (Runtime module namespace reference)
- uilogging.performance.hangar.loggers — IMPORTS → logging (Runtime module namespace reference)
- uilogging.performance.hangar.loggers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:02Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 30 relationships.
