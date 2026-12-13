# helpers.uniprof.regions runtime API

- Module: helpers.uniprof.regions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:24Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### helpers.uniprof.regions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "_MAX_RGB_COLOR", 
    "_RegionDecorator", 
    "_logger", 
    "_makeColorFromLabel", 
    "_regions", 
    "absolute_import", 
    "enterToRegion", 
    "exitFromRegion", 
    "functools", 
    "logging", 
    "regionDecorator"
  ]
}

### helpers.uniprof.regions._MAX_RGB_COLOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.uniprof.regions._RegionDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_enter", 
    "_exit", 
    "_label", 
    "_trackEnter", 
    "_trackExit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.uniprof.regions._RegionDecorator._enter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.uniprof.regions._RegionDecorator"
}

### helpers.uniprof.regions._RegionDecorator._exit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.uniprof.regions._RegionDecorator"
}

### helpers.uniprof.regions._logger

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

### helpers.uniprof.regions._makeColorFromLabel

- Kind: function
- Signature: (label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.uniprof.regions.enterToRegion

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.uniprof.regions.exitFromRegion

- Kind: function
- Signature: (label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.uniprof.regions.regionDecorator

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

- helpers.uniprof.regions._RegionDecorator — DECLARES_METHOD → helpers.uniprof.regions._RegionDecorator._enter (Runtime class dictionary)
- helpers.uniprof.regions._RegionDecorator — DECLARES_METHOD → helpers.uniprof.regions._RegionDecorator._exit (Runtime class dictionary)
- helpers.uniprof.regions._RegionDecorator — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.uniprof.regions — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- helpers.uniprof.regions — IMPORTS → BigWorld (Runtime module namespace reference)
- helpers.uniprof.regions — IMPORTS → functools (Runtime module namespace reference)
- helpers.uniprof.regions — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:24Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 7 relationships.
