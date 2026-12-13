# items.readers.chassis_readers runtime API

- Module: items.readers.chassis_readers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:48Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### items.readers.chassis_readers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "IS_CLIENT", 
    "IS_EDITOR", 
    "IS_UE_EDITOR", 
    "LOG_ERROR", 
    "ResMgr", 
    "SplineTrackPairDesc", 
    "Vehicular", 
    "_xml", 
    "absolute_import", 
    "chassis_components", 
    "component_constants", 
    "intern", 
    "lrange", 
    "math", 
    "readGroundNodesAndGroups", 
    "readLeveredSuspension", 
    "readSplineConfig", 
    "readSplineTrackPairDesc", 
    "readTraces", 
    "readTrackBasicParams", 
    "readTrackNodes", 
    "readTrackSplineParams", 
    "readWheelsAndGroups", 
    "shared_readers"
  ]
}

### items.readers.chassis_readers.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.readers.chassis_readers.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.readers.chassis_readers.IS_UE_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.readers.chassis_readers.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.chassis_readers.SplineTrackPairDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_getModelSet", 
    "atlasUTiles", 
    "atlasVTiles", 
    "leftDesc", 
    "prerequisites", 
    "rightDesc", 
    "segment2ModelLeft", 
    "segment2ModelRight", 
    "segment2Offset", 
    "segmentLength", 
    "segmentModelLeft", 
    "segmentModelRight", 
    "segmentModelSets", 
    "segmentOffset", 
    "trackPairIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.readers.chassis_readers.SplineTrackPairDesc._getModelSet

- Kind: method
- Signature: (self, modelSetName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.chassis_readers.SplineTrackPairDesc"
}

### items.readers.chassis_readers.SplineTrackPairDesc.prerequisites

- Kind: method
- Signature: (self, modelSet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.chassis_readers.SplineTrackPairDesc"
}

### items.readers.chassis_readers.SplineTrackPairDesc.segment2ModelLeft

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.chassis_readers.SplineTrackPairDesc"
}

### items.readers.chassis_readers.SplineTrackPairDesc.segment2ModelRight

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.chassis_readers.SplineTrackPairDesc"
}

### items.readers.chassis_readers.SplineTrackPairDesc.segmentModelLeft

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.chassis_readers.SplineTrackPairDesc"
}

### items.readers.chassis_readers.SplineTrackPairDesc.segmentModelRight

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.chassis_readers.SplineTrackPairDesc"
}

### items.readers.chassis_readers.intern

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

Attributes JSON:
{
  "callable": true
}

### items.readers.chassis_readers.lrange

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

### items.readers.chassis_readers.readGroundNodesAndGroups

- Kind: function
- Signature: (xmlCtx, section, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.chassis_readers.readLeveredSuspension

- Kind: function
- Signature: (xmlCtx, section, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.chassis_readers.readSplineConfig

- Kind: function
- Signature: (xmlCtx, section, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.chassis_readers.readSplineTrackPairDesc

- Kind: function
- Signature: (xmlCtx, section, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.chassis_readers.readTraces

- Kind: function
- Signature: (xmlCtx, section, centerOffset, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.chassis_readers.readTrackBasicParams

- Kind: function
- Signature: (xmlCtx, section, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.chassis_readers.readTrackNodes

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.chassis_readers.readTrackSplineParams

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.readers.chassis_readers.readWheelsAndGroups

- Kind: function
- Signature: (xmlCtx, section)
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

- items.readers.chassis_readers.SplineTrackPairDesc — DECLARES_METHOD → items.readers.chassis_readers.SplineTrackPairDesc._getModelSet (Runtime class dictionary)
- items.readers.chassis_readers.SplineTrackPairDesc — DECLARES_METHOD → items.readers.chassis_readers.SplineTrackPairDesc.prerequisites (Runtime class dictionary)
- items.readers.chassis_readers.SplineTrackPairDesc — DECLARES_METHOD → items.readers.chassis_readers.SplineTrackPairDesc.segment2ModelLeft (Runtime class dictionary)
- items.readers.chassis_readers.SplineTrackPairDesc — DECLARES_METHOD → items.readers.chassis_readers.SplineTrackPairDesc.segment2ModelRight (Runtime class dictionary)
- items.readers.chassis_readers.SplineTrackPairDesc — DECLARES_METHOD → items.readers.chassis_readers.SplineTrackPairDesc.segmentModelLeft (Runtime class dictionary)
- items.readers.chassis_readers.SplineTrackPairDesc — DECLARES_METHOD → items.readers.chassis_readers.SplineTrackPairDesc.segmentModelRight (Runtime class dictionary)
- items.readers.chassis_readers.SplineTrackPairDesc — INHERITS → __builtin__.object (Runtime class __bases__)
- items.readers.chassis_readers — IMPORTS → ResMgr (Runtime module namespace reference)
- items.readers.chassis_readers — IMPORTS → Vehicular (Runtime module namespace reference)
- items.readers.chassis_readers — IMPORTS → items._xml (Runtime module namespace reference)
- items.readers.chassis_readers — IMPORTS → items.components.chassis_components (Runtime module namespace reference)
- items.readers.chassis_readers — IMPORTS → items.components.component_constants (Runtime module namespace reference)
- items.readers.chassis_readers — IMPORTS → items.readers.shared_readers (Runtime module namespace reference)
- items.readers.chassis_readers — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:48Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 14 relationships.
