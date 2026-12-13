# uilogging.limited_ui.loggers runtime API

- Module: uilogging.limited_ui.loggers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:10Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### uilogging.limited_ui.loggers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "FEATURE", 
    "LimitedUILogActions", 
    "LimitedUILogger", 
    "MetricsLogger", 
    "absolute_import", 
    "typing"
  ]
}

### uilogging.limited_ui.loggers.FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.limited_ui.loggers.LimitedUILogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CLICK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.limited_ui.loggers.LimitedUILogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "handleClickOnce"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### uilogging.limited_ui.loggers.LimitedUILogger.handleClickOnce

- Kind: method
- Signature: (self, item, parentScreen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.limited_ui.loggers.LimitedUILogger"
}

### uilogging.limited_ui.loggers.MetricsLogger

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

### uilogging.limited_ui.loggers.MetricsLogger.log

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.limited_ui.loggers.MetricsLogger"
}

### uilogging.limited_ui.loggers.MetricsLogger.logOnce

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.limited_ui.loggers.MetricsLogger"
}

### uilogging.limited_ui.loggers.MetricsLogger.stopAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.limited_ui.loggers.MetricsLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- uilogging.limited_ui.loggers.LimitedUILogActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.limited_ui.loggers.LimitedUILogger — DECLARES_METHOD → uilogging.limited_ui.loggers.LimitedUILogger.handleClickOnce (Runtime class dictionary)
- uilogging.limited_ui.loggers.LimitedUILogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.limited_ui.loggers.MetricsLogger — DECLARES_METHOD → uilogging.limited_ui.loggers.MetricsLogger.log (Runtime class dictionary)
- uilogging.limited_ui.loggers.MetricsLogger — DECLARES_METHOD → uilogging.limited_ui.loggers.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.limited_ui.loggers.MetricsLogger — DECLARES_METHOD → uilogging.limited_ui.loggers.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.limited_ui.loggers.MetricsLogger — INHERITS → uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.limited_ui.loggers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:10Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
