# persistent_data_cache.fault_tolerance runtime API

- Module: persistent_data_cache.fault_tolerance
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:13Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### persistent_data_cache.fault_tolerance

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "FaultTolerance", 
    "_FAILED_TO_LOAD_COUNT_KEY", 
    "_FAILED_TO_LOAD_COUNT_LIMIT", 
    "_FAILED_TO_SAVE_COUNT_KEY", 
    "_FAILED_TO_SAVE_COUNT_LIMIT", 
    "_PREFS_NAME", 
    "_VERSION_KEY", 
    "_g_faultTolerance", 
    "_loadData", 
    "_logger", 
    "absolute_import", 
    "base64_utils", 
    "fini", 
    "getLogger", 
    "init", 
    "typing"
  ]
}

### persistent_data_cache.fault_tolerance.FaultTolerance

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_data", 
    "_increaseCount", 
    "_modified", 
    "_resetCount", 
    "_userPrefs", 
    "_version", 
    "fini", 
    "increaseFailedToLoadCount", 
    "increaseFailedToSaveCount", 
    "isLimitsReached", 
    "resetFailedToLoadCount", 
    "resetFailedToSaveCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache.fault_tolerance.FaultTolerance._increaseCount

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.fault_tolerance.FaultTolerance"
}

### persistent_data_cache.fault_tolerance.FaultTolerance._resetCount

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.fault_tolerance.FaultTolerance"
}

### persistent_data_cache.fault_tolerance.FaultTolerance.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.fault_tolerance.FaultTolerance"
}

### persistent_data_cache.fault_tolerance.FaultTolerance.increaseFailedToLoadCount

- Kind: method
- Signature: (self, error)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.fault_tolerance.FaultTolerance"
}

### persistent_data_cache.fault_tolerance.FaultTolerance.increaseFailedToSaveCount

- Kind: method
- Signature: (self, error)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.fault_tolerance.FaultTolerance"
}

### persistent_data_cache.fault_tolerance.FaultTolerance.isLimitsReached

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.fault_tolerance.FaultTolerance"
}

### persistent_data_cache.fault_tolerance.FaultTolerance.resetFailedToLoadCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.fault_tolerance.FaultTolerance"
}

### persistent_data_cache.fault_tolerance.FaultTolerance.resetFailedToSaveCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.fault_tolerance.FaultTolerance"
}

### persistent_data_cache.fault_tolerance._FAILED_TO_LOAD_COUNT_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### persistent_data_cache.fault_tolerance._FAILED_TO_LOAD_COUNT_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### persistent_data_cache.fault_tolerance._FAILED_TO_SAVE_COUNT_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### persistent_data_cache.fault_tolerance._FAILED_TO_SAVE_COUNT_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### persistent_data_cache.fault_tolerance._PREFS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### persistent_data_cache.fault_tolerance._VERSION_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### persistent_data_cache.fault_tolerance._loadData

- Kind: function
- Signature: (version, userPrefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### persistent_data_cache.fault_tolerance._logger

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

### persistent_data_cache.fault_tolerance.fini

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### persistent_data_cache.fault_tolerance.getLogger

- Kind: function
- Signature: (*names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### persistent_data_cache.fault_tolerance.init

- Kind: function
- Signature: (version, userPrefs)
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

- persistent_data_cache.fault_tolerance.FaultTolerance — DECLARES_METHOD → persistent_data_cache.fault_tolerance.FaultTolerance._increaseCount (Runtime class dictionary)
- persistent_data_cache.fault_tolerance.FaultTolerance — DECLARES_METHOD → persistent_data_cache.fault_tolerance.FaultTolerance._resetCount (Runtime class dictionary)
- persistent_data_cache.fault_tolerance.FaultTolerance — DECLARES_METHOD → persistent_data_cache.fault_tolerance.FaultTolerance.fini (Runtime class dictionary)
- persistent_data_cache.fault_tolerance.FaultTolerance — DECLARES_METHOD → persistent_data_cache.fault_tolerance.FaultTolerance.increaseFailedToLoadCount (Runtime class dictionary)
- persistent_data_cache.fault_tolerance.FaultTolerance — DECLARES_METHOD → persistent_data_cache.fault_tolerance.FaultTolerance.increaseFailedToSaveCount (Runtime class dictionary)
- persistent_data_cache.fault_tolerance.FaultTolerance — DECLARES_METHOD → persistent_data_cache.fault_tolerance.FaultTolerance.isLimitsReached (Runtime class dictionary)
- persistent_data_cache.fault_tolerance.FaultTolerance — DECLARES_METHOD → persistent_data_cache.fault_tolerance.FaultTolerance.resetFailedToLoadCount (Runtime class dictionary)
- persistent_data_cache.fault_tolerance.FaultTolerance — DECLARES_METHOD → persistent_data_cache.fault_tolerance.FaultTolerance.resetFailedToSaveCount (Runtime class dictionary)
- persistent_data_cache.fault_tolerance.FaultTolerance — INHERITS → __builtin__.object (Runtime class __bases__)
- persistent_data_cache.fault_tolerance — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- persistent_data_cache.fault_tolerance — IMPORTS → helpers.base64_utils (Runtime module namespace reference)
- persistent_data_cache.fault_tolerance — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:13Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 12 relationships.
