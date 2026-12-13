# persistent_data_cache_common.common runtime API

- Module: persistent_data_cache_common.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:13Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### persistent_data_cache_common.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "DEFAULT_SAVING_TIMEOUT", 
    "LOGGER_NAME", 
    "MeasureExecutionTime", 
    "_logger", 
    "absolute_import", 
    "contextmanager", 
    "getLogger", 
    "logging", 
    "time", 
    "typing"
  ]
}

### persistent_data_cache_common.common.DEFAULT_SAVING_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### persistent_data_cache_common.common.LOGGER_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### persistent_data_cache_common.common.MeasureExecutionTime

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_createMetricName", 
    "_logger", 
    "_metricName", 
    "_totalTime", 
    "printTotalTime", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache_common.common.MeasureExecutionTime._createMetricName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.common.MeasureExecutionTime"
}

### persistent_data_cache_common.common.MeasureExecutionTime.printTotalTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.common.MeasureExecutionTime"
}

### persistent_data_cache_common.common.MeasureExecutionTime.start

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.common.MeasureExecutionTime"
}

### persistent_data_cache_common.common._logger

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

### persistent_data_cache_common.common.contextmanager

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### persistent_data_cache_common.common.getLogger

- Kind: function
- Signature: (*names)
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

- persistent_data_cache_common.common.MeasureExecutionTime — DECLARES_METHOD → persistent_data_cache_common.common.MeasureExecutionTime._createMetricName (Runtime class dictionary)
- persistent_data_cache_common.common.MeasureExecutionTime — DECLARES_METHOD → persistent_data_cache_common.common.MeasureExecutionTime.printTotalTime (Runtime class dictionary)
- persistent_data_cache_common.common.MeasureExecutionTime — DECLARES_METHOD → persistent_data_cache_common.common.MeasureExecutionTime.start (Runtime class dictionary)
- persistent_data_cache_common.common.MeasureExecutionTime — INHERITS → __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.common — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- persistent_data_cache_common.common — IMPORTS → logging (Runtime module namespace reference)
- persistent_data_cache_common.common — IMPORTS → time (Runtime module namespace reference)
- persistent_data_cache_common.common — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:13Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 8 relationships.
