# prestige_system runtime API

- Module: prestige_system
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:25Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### prestige_system

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "LOG_DEBUG", 
    "LOG_DEBUG_DEV", 
    "PrestigeConstants", 
    "TYPE_CHECKING", 
    "_g_cache", 
    "absolute_import", 
    "applyOverridePoints", 
    "buildDossiers2Cache", 
    "computeAllPrestigePoints", 
    "computeLevelCost", 
    "computePrestigeCache", 
    "computePrestigePoints", 
    "copy", 
    "getCache", 
    "getDossiers2Cache", 
    "lrange", 
    "preprocessLevels", 
    "prestige_common", 
    "prestige_milestones_common", 
    "viewvalues", 
    "zip"
  ]
}

### prestige_system.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### prestige_system.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### prestige_system.PrestigeConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "GRADES_NUMBER", 
    "GRADE_MIN_LEVEL", 
    "MAX_GRADE_MARK_ID", 
    "PRESTIGE_MAX_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### prestige_system.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### prestige_system.applyOverridePoints

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### prestige_system.buildDossiers2Cache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### prestige_system.computeAllPrestigePoints

- Kind: function
- Signature: (defaultLevels, overrideItems, allVehicleDescrs, defaultLevelCostArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### prestige_system.computeLevelCost

- Kind: function
- Signature: (levelCostArgs, levels)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### prestige_system.computePrestigeCache

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### prestige_system.computePrestigePoints

- Kind: function
- Signature: (override)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### prestige_system.copy

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### prestige_system.getCache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### prestige_system.getDossiers2Cache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### prestige_system.lrange

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

Attributes JSON:
{
  "callable": true
}

### prestige_system.preprocessLevels

- Kind: function
- Signature: (levels)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### prestige_system.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### prestige_system.zip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- prestige_system.PrestigeConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- prestige_system.zip — INHERITS → __builtin__.object (Runtime class __bases__)
- prestige_system — IMPORTS → prestige_system.prestige_common (Runtime module namespace reference)
- prestige_system — IMPORTS → prestige_system.prestige_milestones_common (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:25Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 4 relationships.
