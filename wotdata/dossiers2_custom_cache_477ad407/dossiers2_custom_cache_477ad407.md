# dossiers2.custom.cache runtime API

- Module: dossiers2.custom.cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:15Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### dossiers2.custom.cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "CollectorVehicleConsts", 
    "EXCLUDE_VEHICLE_BY_TAGS", 
    "PRESTIGE_ALLOWED_TAGS", 
    "_g_cache", 
    "absolute_import", 
    "buildCache", 
    "getCache", 
    "nations", 
    "vehicles", 
    "viewvalues", 
    "xrange"
  ]
}

### dossiers2.custom.cache.CollectorVehicleConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COLLECTOR_MEDAL_PREFIX", 
    "COLLECTOR_VEHICLES_TAG", 
    "CONFIG_NAME", 
    "IS_ENABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.custom.cache.buildCache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.cache.getCache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.cache.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### dossiers2.custom.cache.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- dossiers2.custom.cache.CollectorVehicleConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.cache.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.custom.cache — IMPORTS → items.vehicles (Runtime module namespace reference)
- dossiers2.custom.cache — IMPORTS → nations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:15Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 4 relationships.
