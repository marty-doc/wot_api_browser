# uilogging.core.log runtime API

- Module: uilogging.core.log
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:56Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### uilogging.core.log

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DEFAULT_LOGGER_NAME", 
    "LogLevels", 
    "LogRecord", 
    "_logger", 
    "absolute_import", 
    "constants", 
    "convertEnum", 
    "getClientBuildVersion", 
    "logging", 
    "time_utils", 
    "typing", 
    "viewitems"
  ]
}

### uilogging.core.log.DEFAULT_LOGGER_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.core.log.LogLevels

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### uilogging.core.log.LogRecord

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_properties", 
    "action", 
    "broken", 
    "feature", 
    "group", 
    "level", 
    "partnerID", 
    "time", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.core.log.LogRecord.action

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.log.LogRecord"
}

### uilogging.core.log.LogRecord.broken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.log.LogRecord"
}

### uilogging.core.log.LogRecord.feature

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.log.LogRecord"
}

### uilogging.core.log.LogRecord.group

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.log.LogRecord"
}

### uilogging.core.log.LogRecord.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.log.LogRecord"
}

### uilogging.core.log.LogRecord.partnerID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.log.LogRecord"
}

### uilogging.core.log.LogRecord.time

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.log.LogRecord"
}

### uilogging.core.log.LogRecord.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.core.log.LogRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/core/log.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.core.log._logger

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

### uilogging.core.log.convertEnum

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/core/common.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.core.log.getClientBuildVersion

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
    "filename": "scripts/client/uilogging/core/common.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.core.log.viewitems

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

- uilogging.core.log.LogLevels — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.core.log.LogRecord — DECLARES_METHOD → uilogging.core.log.LogRecord.toDict (Runtime class dictionary)
- uilogging.core.log.LogRecord — DECLARES_PROPERTY → uilogging.core.log.LogRecord.action (Runtime property descriptor)
- uilogging.core.log.LogRecord — DECLARES_PROPERTY → uilogging.core.log.LogRecord.broken (Runtime property descriptor)
- uilogging.core.log.LogRecord — DECLARES_PROPERTY → uilogging.core.log.LogRecord.feature (Runtime property descriptor)
- uilogging.core.log.LogRecord — DECLARES_PROPERTY → uilogging.core.log.LogRecord.group (Runtime property descriptor)
- uilogging.core.log.LogRecord — DECLARES_PROPERTY → uilogging.core.log.LogRecord.level (Runtime property descriptor)
- uilogging.core.log.LogRecord — DECLARES_PROPERTY → uilogging.core.log.LogRecord.partnerID (Runtime property descriptor)
- uilogging.core.log.LogRecord — DECLARES_PROPERTY → uilogging.core.log.LogRecord.time (Runtime property descriptor)
- uilogging.core.log.LogRecord — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.core.log — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- uilogging.core.log — IMPORTS → constants (Runtime module namespace reference)
- uilogging.core.log — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- uilogging.core.log — IMPORTS → logging (Runtime module namespace reference)
- uilogging.core.log — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:56Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 15 relationships.
