# holiday_ops.ui_logging.loggers runtime API

- Module: holiday_ops.ui_logging.loggers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:25Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### holiday_ops.ui_logging.loggers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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
  "attribute_count": 13, 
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
  "attribute_count": 4, 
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
  "attribute_count": 13, 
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
  "attribute_count": 13, 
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
  "attribute_count": 4, 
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
  "owner_class": "holiday_ops.ui_logging.loggers.HOTowerLogger"
}

### holiday_ops.ui_logging.loggers.MetricsLogger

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

### holiday_ops.ui_logging.loggers.MetricsLogger.log

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ui_logging.loggers.MetricsLogger"
}

### holiday_ops.ui_logging.loggers.MetricsLogger.logOnce

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ui_logging.loggers.MetricsLogger"
}

### holiday_ops.ui_logging.loggers.MetricsLogger.stopAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.ui_logging.loggers.MetricsLogger"
}

### holiday_ops.ui_logging.loggers.noexcept

- Kind: function
- Signature: (func)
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

- 2026-12-13T12:32:25Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 13 relationships.
