# blueprints runtime API

- Module: blueprints
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:18Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### blueprints

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BlueprintTypes", 
    "BlueprintsException", 
    "FragmentLayouts", 
    "FragmentTypes", 
    "IS_CLIENT", 
    "LOG_CURRENT_EXCEPTION", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "SoftException", 
    "_CONFIG_FILE", 
    "_getAllDisabledVehicles", 
    "_readBlueprints", 
    "_readConversionCoefs", 
    "absolute_import", 
    "g_cache", 
    "getAllResearchableVehicles", 
    "getAllowedVehiclesForBlueprints", 
    "getHelperCache", 
    "init", 
    "isNationResearchedForBlueprints", 
    "makeDefaults", 
    "nations", 
    "readConfig", 
    "singleton", 
    "typing", 
    "wipe", 
    "xrange"
  ]
}

### blueprints.BlueprintsException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### blueprints.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### blueprints.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.MAX_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### blueprints.MIN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### blueprints.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### blueprints._CONFIG_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### blueprints._getAllDisabledVehicles

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints._readBlueprints

- Kind: function
- Signature: (reader, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints._readConversionCoefs

- Kind: function
- Signature: (section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.g_cache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_g_cache__cfg", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "blueprints.g_cache"
}

### blueprints.getAllResearchableVehicles

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.getAllowedVehiclesForBlueprints

- Kind: function
- Signature: (unlocks, initialUnlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.getHelperCache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.init

- Kind: function
- Signature: (gameParams=, nofail=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.isNationResearchedForBlueprints

- Kind: function
- Signature: (nationID, defaultUnlocks, unlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.makeDefaults

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.readConfig

- Kind: function
- Signature: (verbose, **overrides)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.singleton

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.wipe

- Kind: function
- Signature: (blueprints_cfg, pdata, leaveGold)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### blueprints.xrange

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

- blueprints.BlueprintsException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- blueprints.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- blueprints.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- blueprints — EXPOSES_RUNTIME_INSTANCE → blueprints.g_cache (Instance found in module global namespace)
- blueprints — IMPORTS → blueprints.BlueprintTypes (Runtime module namespace reference)
- blueprints — IMPORTS → blueprints.FragmentLayouts (Runtime module namespace reference)
- blueprints — IMPORTS → blueprints.FragmentTypes (Runtime module namespace reference)
- blueprints — IMPORTS → nations (Runtime module namespace reference)
- blueprints — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:18Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 9 relationships.
