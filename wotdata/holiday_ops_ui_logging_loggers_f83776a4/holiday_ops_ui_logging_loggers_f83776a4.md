# holiday_ops.ui_logging.loggers runtime API

- Module: holiday_ops.ui_logging.loggers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:56:47Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### holiday_ops.ui_logging.loggers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ENVIRONMENT_STATE_MAPPING", 
    "FEATURE", 
    "HOLogActions", 
    "HOLogger", 
    "HOObjects", 
    "HOParentScreens", 
    "HOTowerLogger", 
    "MetricsLogger", 
    "absolute_import", 
    "noexcept"
  ]
}

### holiday_ops.ui_logging.loggers.FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.ui_logging.loggers.HOLogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CLICK", 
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

### holiday_ops.ui_logging.loggers.HOLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### holiday_ops.ui_logging.loggers.HOObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "TOWER", 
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

### holiday_ops.ui_logging.loggers.HOParentScreens

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "HANGAR", 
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

### holiday_ops.ui_logging.loggers.HOTowerLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "logClick"
  ], 
  "bases": [
    "holiday_ops.ui_logging.loggers.HOLogger"
  ]
}

### holiday_ops.ui_logging.loggers.HOTowerLogger.logClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ui_logging.loggers.HOTowerLogger", 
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

### holiday_ops.ui_logging.loggers.MetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

### holiday_ops.ui_logging.loggers.MetricsLogger.log

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ui_logging.loggers.MetricsLogger", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ui_logging.loggers.MetricsLogger.logOnce

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ui_logging.loggers.MetricsLogger", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ui_logging.loggers.MetricsLogger.stopAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ui_logging.loggers.MetricsLogger", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel", 
      "timeLimit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20", 
      "0.0"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.ui_logging.loggers.noexcept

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

- holiday_ops.ui_logging.loggers.HOLogActions — INHERITS → __builtin__.str (Runtime class __bases__)
- holiday_ops.ui_logging.loggers.HOLogActions — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.ui_logging.loggers.HOLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- holiday_ops.ui_logging.loggers.HOObjects — INHERITS → __builtin__.str (Runtime class __bases__)
- holiday_ops.ui_logging.loggers.HOObjects — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.ui_logging.loggers.HOParentScreens — INHERITS → __builtin__.str (Runtime class __bases__)
- holiday_ops.ui_logging.loggers.HOParentScreens — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.ui_logging.loggers.HOTowerLogger — DECLARES_METHOD → holiday_ops.ui_logging.loggers.HOTowerLogger.logClick (Runtime class dictionary)
- holiday_ops.ui_logging.loggers.HOTowerLogger — INHERITS → holiday_ops.ui_logging.loggers.HOLogger (Runtime class __bases__)
- holiday_ops.ui_logging.loggers.MetricsLogger — DECLARES_METHOD → holiday_ops.ui_logging.loggers.MetricsLogger.log (Runtime class dictionary)
- holiday_ops.ui_logging.loggers.MetricsLogger — DECLARES_METHOD → holiday_ops.ui_logging.loggers.MetricsLogger.logOnce (Runtime class dictionary)
- holiday_ops.ui_logging.loggers.MetricsLogger — DECLARES_METHOD → holiday_ops.ui_logging.loggers.MetricsLogger.stopAction (Runtime class dictionary)
- holiday_ops.ui_logging.loggers.MetricsLogger — INHERITS → uilogging.base.logger._BaseLogger (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:56:47Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 13 relationships.
