# ArenaObserverInfoComp7Component runtime API

- Module: ArenaObserverInfoComp7Component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:11Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### ArenaObserverInfoComp7Component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ArenaObserverInfoComp7Component", 
    "BigWorld", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

### ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "onDestroy", 
    "setNested_poiInfo", 
    "setNested_teamBasesInfo", 
    "setNested_vehiclesInfo", 
    "setSlice_poiInfo", 
    "setSlice_teamBasesInfo", 
    "setSlice_vehiclesInfo"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component"
}

### ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.setNested_poiInfo

- Kind: method
- Signature: (self, changePath, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component"
}

### ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.setNested_teamBasesInfo

- Kind: method
- Signature: (self, changePath, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component"
}

### ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.setNested_vehiclesInfo

- Kind: method
- Signature: (self, changePath, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component"
}

### ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.setSlice_poiInfo

- Kind: method
- Signature: (self, changePath, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component"
}

### ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.setSlice_teamBasesInfo

- Kind: method
- Signature: (self, changePath, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component"
}

### ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.setSlice_vehiclesInfo

- Kind: method
- Signature: (self, changePath, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component"
}

### ArenaObserverInfoComp7Component._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component — DECLARES_METHOD → ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.onDestroy (Runtime class dictionary)
- ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component — DECLARES_METHOD → ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.setNested_poiInfo (Runtime class dictionary)
- ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component — DECLARES_METHOD → ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.setNested_teamBasesInfo (Runtime class dictionary)
- ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component — DECLARES_METHOD → ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.setNested_vehiclesInfo (Runtime class dictionary)
- ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component — DECLARES_METHOD → ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.setSlice_poiInfo (Runtime class dictionary)
- ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component — DECLARES_METHOD → ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.setSlice_teamBasesInfo (Runtime class dictionary)
- ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component — DECLARES_METHOD → ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component.setSlice_vehiclesInfo (Runtime class dictionary)
- ArenaObserverInfoComp7Component.ArenaObserverInfoComp7Component — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- ArenaObserverInfoComp7Component — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- ArenaObserverInfoComp7Component — IMPORTS → BigWorld (Runtime module namespace reference)
- ArenaObserverInfoComp7Component — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:31Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 11 relationships.
