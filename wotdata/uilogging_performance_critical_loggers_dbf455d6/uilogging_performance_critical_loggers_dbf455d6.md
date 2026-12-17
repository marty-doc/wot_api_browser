# uilogging.performance.critical.loggers runtime API

- Module: uilogging.performance.critical.loggers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:01Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### uilogging.performance.critical.loggers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "DEFAULT_LOGGER_NAME", 
    "Features", 
    "Groups", 
    "LogActions", 
    "Logger", 
    "MemoryCriticalLogger", 
    "_logger", 
    "absolute_import", 
    "getClientSessionID", 
    "logging", 
    "noexcept"
  ]
}

### uilogging.performance.critical.loggers.DEFAULT_LOGGER_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.performance.critical.loggers.Features

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "MEMORY_CRITICAL", 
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

### uilogging.performance.critical.loggers.Groups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "EVENT", 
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

### uilogging.performance.critical.loggers.LogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "MEMORY_CRITICAL_EVENT", 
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

### uilogging.performance.critical.loggers.Logger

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

### uilogging.performance.critical.loggers.Logger._log

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.critical.loggers.Logger", 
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

### uilogging.performance.critical.loggers.Logger._logImmediately

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.critical.loggers.Logger", 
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

### uilogging.performance.critical.loggers.Logger._logOnce

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.critical.loggers.Logger", 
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

### uilogging.performance.critical.loggers.Logger._stopAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.critical.loggers.Logger", 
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

### uilogging.performance.critical.loggers.Logger.disabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.performance.critical.loggers.Logger"
}

### uilogging.performance.critical.loggers.Logger.ensureSession

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.critical.loggers.Logger", 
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

### uilogging.performance.critical.loggers.Logger.reset

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.critical.loggers.Logger", 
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

### uilogging.performance.critical.loggers.Logger.resumeAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.critical.loggers.Logger", 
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

### uilogging.performance.critical.loggers.Logger.startAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.critical.loggers.Logger", 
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

### uilogging.performance.critical.loggers.Logger.suspendAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.critical.loggers.Logger", 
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

### uilogging.performance.critical.loggers.MemoryCriticalLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "initialize", 
    "log"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

### uilogging.performance.critical.loggers.MemoryCriticalLogger.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.critical.loggers.MemoryCriticalLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/performance/critical/loggers.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.performance.critical.loggers.MemoryCriticalLogger.log

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.performance.critical.loggers.MemoryCriticalLogger", 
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

### uilogging.performance.critical.loggers._logger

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

### uilogging.performance.critical.loggers.getClientSessionID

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

### uilogging.performance.critical.loggers.noexcept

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

- uilogging.performance.critical.loggers.Features — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.performance.critical.loggers.Features — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.performance.critical.loggers.Groups — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.performance.critical.loggers.Groups — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.performance.critical.loggers.LogActions — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.performance.critical.loggers.LogActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.performance.critical.loggers.Logger — DECLARES_METHOD → uilogging.performance.critical.loggers.Logger._log (Runtime class dictionary)
- uilogging.performance.critical.loggers.Logger — DECLARES_METHOD → uilogging.performance.critical.loggers.Logger._logImmediately (Runtime class dictionary)
- uilogging.performance.critical.loggers.Logger — DECLARES_METHOD → uilogging.performance.critical.loggers.Logger._logOnce (Runtime class dictionary)
- uilogging.performance.critical.loggers.Logger — DECLARES_METHOD → uilogging.performance.critical.loggers.Logger._stopAction (Runtime class dictionary)
- uilogging.performance.critical.loggers.Logger — DECLARES_METHOD → uilogging.performance.critical.loggers.Logger.ensureSession (Runtime class dictionary)
- uilogging.performance.critical.loggers.Logger — DECLARES_METHOD → uilogging.performance.critical.loggers.Logger.reset (Runtime class dictionary)
- uilogging.performance.critical.loggers.Logger — DECLARES_METHOD → uilogging.performance.critical.loggers.Logger.resumeAction (Runtime class dictionary)
- uilogging.performance.critical.loggers.Logger — DECLARES_METHOD → uilogging.performance.critical.loggers.Logger.startAction (Runtime class dictionary)
- uilogging.performance.critical.loggers.Logger — DECLARES_METHOD → uilogging.performance.critical.loggers.Logger.suspendAction (Runtime class dictionary)
- uilogging.performance.critical.loggers.Logger — DECLARES_PROPERTY → uilogging.performance.critical.loggers.Logger.disabled (Runtime property descriptor)
- uilogging.performance.critical.loggers.Logger — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.performance.critical.loggers.MemoryCriticalLogger — DECLARES_METHOD → uilogging.performance.critical.loggers.MemoryCriticalLogger.initialize (Runtime class dictionary)
- uilogging.performance.critical.loggers.MemoryCriticalLogger — DECLARES_METHOD → uilogging.performance.critical.loggers.MemoryCriticalLogger.log (Runtime class dictionary)
- uilogging.performance.critical.loggers.MemoryCriticalLogger — INHERITS → uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.performance.critical.loggers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- uilogging.performance.critical.loggers — IMPORTS → BigWorld (Runtime module namespace reference)
- uilogging.performance.critical.loggers — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:01Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 23 relationships.
