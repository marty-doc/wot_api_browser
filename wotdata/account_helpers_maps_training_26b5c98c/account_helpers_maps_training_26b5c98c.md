# account_helpers.maps_training runtime API

- Module: account_helpers.maps_training
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:06Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### account_helpers.maps_training

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AccountCommands", 
    "DEFAULT_PROGRESS_VALUE", 
    "Event", 
    "MAX_SCENARIO_PROGRESS", 
    "MT_PDATA_KEY", 
    "MapsTraining", 
    "VEHICLE_TYPE", 
    "absolute_import", 
    "extractScenarioProgress", 
    "partial", 
    "synchronizeDicts"
  ]
}

### account_helpers.maps_training.DEFAULT_PROGRESS_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.maps_training.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### account_helpers.maps_training.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.maps_training.Event"
}

### account_helpers.maps_training.MAX_SCENARIO_PROGRESS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.maps_training.MT_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.maps_training.MapsTraining

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_MapsTraining__getResult", 
    "_MapsTraining__onGetCacheResponse", 
    "getCache", 
    "getGeometryData", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.maps_training.MapsTraining._MapsTraining__getResult

- Kind: method
- Signature: (self, progress, vehType, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.maps_training.MapsTraining"
}

### account_helpers.maps_training.MapsTraining._MapsTraining__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.maps_training.MapsTraining"
}

### account_helpers.maps_training.MapsTraining.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.maps_training.MapsTraining"
}

### account_helpers.maps_training.MapsTraining.getGeometryData

- Kind: method
- Signature: (self, geometryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.maps_training.MapsTraining"
}

### account_helpers.maps_training.MapsTraining.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.maps_training.MapsTraining"
}

### account_helpers.maps_training.MapsTraining.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.maps_training.MapsTraining"
}

### account_helpers.maps_training.MapsTraining.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.maps_training.MapsTraining"
}

### account_helpers.maps_training.MapsTraining.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.maps_training.MapsTraining"
}

### account_helpers.maps_training.VEHICLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL_TEAMS", 
    "ALL_TYPES", 
    "HEAVY", 
    "MEDIUM", 
    "OFFSET", 
    "TEAM1", 
    "TEAM2"
  ], 
  "bases": []
}

### account_helpers.maps_training.extractScenarioProgress

- Kind: function
- Signature: (progress, team, veh_type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.maps_training.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.maps_training.synchronizeDicts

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

- account_helpers.maps_training.Event — DECLARES_METHOD → account_helpers.maps_training.Event.clear (Runtime class dictionary)
- account_helpers.maps_training.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- account_helpers.maps_training.MapsTraining — DECLARES_METHOD → account_helpers.maps_training.MapsTraining._MapsTraining__getResult (Runtime class dictionary)
- account_helpers.maps_training.MapsTraining — DECLARES_METHOD → account_helpers.maps_training.MapsTraining._MapsTraining__onGetCacheResponse (Runtime class dictionary)
- account_helpers.maps_training.MapsTraining — DECLARES_METHOD → account_helpers.maps_training.MapsTraining.getCache (Runtime class dictionary)
- account_helpers.maps_training.MapsTraining — DECLARES_METHOD → account_helpers.maps_training.MapsTraining.getGeometryData (Runtime class dictionary)
- account_helpers.maps_training.MapsTraining — DECLARES_METHOD → account_helpers.maps_training.MapsTraining.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.maps_training.MapsTraining — DECLARES_METHOD → account_helpers.maps_training.MapsTraining.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.maps_training.MapsTraining — DECLARES_METHOD → account_helpers.maps_training.MapsTraining.setAccount (Runtime class dictionary)
- account_helpers.maps_training.MapsTraining — DECLARES_METHOD → account_helpers.maps_training.MapsTraining.synchronize (Runtime class dictionary)
- account_helpers.maps_training.MapsTraining — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.maps_training.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.maps_training — IMPORTS → AccountCommands (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:06Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 13 relationships.
