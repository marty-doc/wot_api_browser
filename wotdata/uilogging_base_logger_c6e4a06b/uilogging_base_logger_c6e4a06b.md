# uilogging.base.logger runtime API

- Module: uilogging.base.logger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:06Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### uilogging.base.logger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BigWorld", 
    "DEFAULT_LOGGER_NAME", 
    "FlowLogger", 
    "IUILoggingCore", 
    "LOGGERS_TYPING", 
    "LogLevels", 
    "MetricsLogger", 
    "_BaseLogger", 
    "_logger", 
    "absolute_import", 
    "createPartnerID", 
    "dependency", 
    "ifUILoggingEnabled", 
    "logging", 
    "noexcept", 
    "typing", 
    "uuid", 
    "wraps"
  ]
}

### uilogging.base.logger.DEFAULT_LOGGER_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.base.logger.FlowLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

### uilogging.base.logger.FlowLogger.log

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.base.logger.FlowLogger"
}

### uilogging.base.logger.FlowLogger.logOnce

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.base.logger.FlowLogger"
}

### uilogging.base.logger.FlowLogger.stopAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.base.logger.FlowLogger"
}

### uilogging.base.logger.IUILoggingCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ensureSession", 
    "fini", 
    "init", 
    "isFeatureEnabled", 
    "log", 
    "logImmediately", 
    "send", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.base.logger.IUILoggingCore.ensureSession

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.base.logger.IUILoggingCore"
}

### uilogging.base.logger.IUILoggingCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.base.logger.IUILoggingCore"
}

### uilogging.base.logger.IUILoggingCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.base.logger.IUILoggingCore"
}

### uilogging.base.logger.IUILoggingCore.isFeatureEnabled

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.base.logger.IUILoggingCore"
}

### uilogging.base.logger.IUILoggingCore.log

- Kind: method
- Signature: (self, feature, group, action, loglevel, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.base.logger.IUILoggingCore"
}

### uilogging.base.logger.IUILoggingCore.logImmediately

- Kind: method
- Signature: (self, feature, group, action, loglevel, **params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.base.logger.IUILoggingCore"
}

### uilogging.base.logger.IUILoggingCore.send

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.base.logger.IUILoggingCore"
}

### uilogging.base.logger.IUILoggingCore.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.base.logger.IUILoggingCore"
}

### uilogging.base.logger.LogLevels

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEBUG", 
    "INFO", 
    "NOTSET", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.base.logger.MetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

### uilogging.base.logger.MetricsLogger.log

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.base.logger.MetricsLogger"
}

### uilogging.base.logger.MetricsLogger.logOnce

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.base.logger.MetricsLogger"
}

### uilogging.base.logger.MetricsLogger.stopAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.base.logger.MetricsLogger"
}

### uilogging.base.logger._BaseLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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

### uilogging.base.logger._BaseLogger._log

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.base.logger._BaseLogger"
}

### uilogging.base.logger._BaseLogger._logImmediately

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.base.logger._BaseLogger"
}

### uilogging.base.logger._BaseLogger._logOnce

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.base.logger._BaseLogger"
}

### uilogging.base.logger._BaseLogger._stopAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.base.logger._BaseLogger"
}

### uilogging.base.logger._BaseLogger.disabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.base.logger._BaseLogger"
}

### uilogging.base.logger._BaseLogger.ensureSession

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.base.logger._BaseLogger"
}

### uilogging.base.logger._BaseLogger.reset

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.base.logger._BaseLogger"
}

### uilogging.base.logger._BaseLogger.resumeAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.base.logger._BaseLogger"
}

### uilogging.base.logger._BaseLogger.startAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.base.logger._BaseLogger"
}

### uilogging.base.logger._BaseLogger.suspendAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.base.logger._BaseLogger"
}

### uilogging.base.logger._logger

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

### uilogging.base.logger.createPartnerID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### uilogging.base.logger.ifUILoggingEnabled

- Kind: function
- Signature: (result=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### uilogging.base.logger.noexcept

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### uilogging.base.logger.wraps

- Kind: function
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

- uilogging.base.logger.FlowLogger — DECLARES_METHOD → uilogging.base.logger.FlowLogger.log (Runtime class dictionary)
- uilogging.base.logger.FlowLogger — DECLARES_METHOD → uilogging.base.logger.FlowLogger.logOnce (Runtime class dictionary)
- uilogging.base.logger.FlowLogger — DECLARES_METHOD → uilogging.base.logger.FlowLogger.stopAction (Runtime class dictionary)
- uilogging.base.logger.FlowLogger — INHERITS → uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.base.logger.IUILoggingCore — DECLARES_METHOD → uilogging.base.logger.IUILoggingCore.ensureSession (Runtime class dictionary)
- uilogging.base.logger.IUILoggingCore — DECLARES_METHOD → uilogging.base.logger.IUILoggingCore.fini (Runtime class dictionary)
- uilogging.base.logger.IUILoggingCore — DECLARES_METHOD → uilogging.base.logger.IUILoggingCore.init (Runtime class dictionary)
- uilogging.base.logger.IUILoggingCore — DECLARES_METHOD → uilogging.base.logger.IUILoggingCore.isFeatureEnabled (Runtime class dictionary)
- uilogging.base.logger.IUILoggingCore — DECLARES_METHOD → uilogging.base.logger.IUILoggingCore.log (Runtime class dictionary)
- uilogging.base.logger.IUILoggingCore — DECLARES_METHOD → uilogging.base.logger.IUILoggingCore.logImmediately (Runtime class dictionary)
- uilogging.base.logger.IUILoggingCore — DECLARES_METHOD → uilogging.base.logger.IUILoggingCore.send (Runtime class dictionary)
- uilogging.base.logger.IUILoggingCore — DECLARES_METHOD → uilogging.base.logger.IUILoggingCore.start (Runtime class dictionary)
- uilogging.base.logger.IUILoggingCore — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.base.logger.LogLevels — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.base.logger.MetricsLogger — DECLARES_METHOD → uilogging.base.logger.MetricsLogger.log (Runtime class dictionary)
- uilogging.base.logger.MetricsLogger — DECLARES_METHOD → uilogging.base.logger.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.base.logger.MetricsLogger — DECLARES_METHOD → uilogging.base.logger.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.base.logger.MetricsLogger — INHERITS → uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.base.logger._BaseLogger — DECLARES_METHOD → uilogging.base.logger._BaseLogger._log (Runtime class dictionary)
- uilogging.base.logger._BaseLogger — DECLARES_METHOD → uilogging.base.logger._BaseLogger._logImmediately (Runtime class dictionary)
- uilogging.base.logger._BaseLogger — DECLARES_METHOD → uilogging.base.logger._BaseLogger._logOnce (Runtime class dictionary)
- uilogging.base.logger._BaseLogger — DECLARES_METHOD → uilogging.base.logger._BaseLogger._stopAction (Runtime class dictionary)
- uilogging.base.logger._BaseLogger — DECLARES_METHOD → uilogging.base.logger._BaseLogger.ensureSession (Runtime class dictionary)
- uilogging.base.logger._BaseLogger — DECLARES_METHOD → uilogging.base.logger._BaseLogger.reset (Runtime class dictionary)
- uilogging.base.logger._BaseLogger — DECLARES_METHOD → uilogging.base.logger._BaseLogger.resumeAction (Runtime class dictionary)
- uilogging.base.logger._BaseLogger — DECLARES_METHOD → uilogging.base.logger._BaseLogger.startAction (Runtime class dictionary)
- uilogging.base.logger._BaseLogger — DECLARES_METHOD → uilogging.base.logger._BaseLogger.suspendAction (Runtime class dictionary)
- uilogging.base.logger._BaseLogger — DECLARES_PROPERTY → uilogging.base.logger._BaseLogger.disabled (Runtime property descriptor)
- uilogging.base.logger._BaseLogger — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.base.logger — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- uilogging.base.logger — IMPORTS → BigWorld (Runtime module namespace reference)
- uilogging.base.logger — IMPORTS → helpers.dependency (Runtime module namespace reference)
- uilogging.base.logger — IMPORTS → logging (Runtime module namespace reference)
- uilogging.base.logger — IMPORTS → typing (Runtime module namespace reference)
- uilogging.base.logger — IMPORTS → uuid (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:06Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 35 relationships.
