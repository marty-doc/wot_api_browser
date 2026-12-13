# gui.battle_control.minimap_utils runtime API

- Module: gui.battle_control.minimap_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:18Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### gui.battle_control.minimap_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "AOI", 
    "AOI_TO_FAR_TIME", 
    "BigWorld", 
    "EPIC_MINIMAP_HIT_AREA", 
    "MINIMAP_SIZE", 
    "Math", 
    "_MAX_SIZE_INDEX", 
    "_METERS_TO_KILOMETERS", 
    "absolute_import", 
    "division", 
    "getCellIdFromPosition", 
    "getCellName", 
    "getMinimapBasePingScale", 
    "getPositionByCellIndex", 
    "getPositionByLocal", 
    "isVehicleInAOI", 
    "makePointInBBoxMatrix", 
    "makePointMatrixByLocal", 
    "makePositionAndScaleMatrix", 
    "makePositionMatrix", 
    "makeScaleMatrix", 
    "math", 
    "math_utils", 
    "metersToMinimapPixels", 
    "old_div", 
    "string"
  ]
}

### gui.battle_control.minimap_utils.AOI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CIRCULAR_AOI_MARGIN", 
    "ENABLE_MANUAL_RULES", 
    "UPDATE_INTERVAL", 
    "VEHICLE_CIRCULAR_AOI_RADIUS", 
    "VEHICLE_CIRCULAR_AOI_RADIUS_HYSTERESIS_MARGIN"
  ], 
  "bases": []
}

### gui.battle_control.minimap_utils.AOI_TO_FAR_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.minimap_utils.EPIC_MINIMAP_HIT_AREA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.minimap_utils._MAX_SIZE_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.minimap_utils._METERS_TO_KILOMETERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.minimap_utils.getCellIdFromPosition

- Kind: function
- Signature: (desiredShotPoint, boundingBox, dimensions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.minimap_utils.getCellName

- Kind: function
- Signature: (cellId, dimensions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.minimap_utils.getMinimapBasePingScale

- Kind: function
- Signature: (minimapSizeIndex, minScale, maxScale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.minimap_utils.getPositionByCellIndex

- Kind: function
- Signature: (cellIndex, bottomLeft, upperRight, dimensions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.minimap_utils.getPositionByLocal

- Kind: function
- Signature: (localX, localY, bottomLeft, upperRight)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.minimap_utils.isVehicleInAOI

- Kind: function
- Signature: (matrix, estimateRadius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.minimap_utils.makePointInBBoxMatrix

- Kind: function
- Signature: (position, bottomLeft, upperRight)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.minimap_utils.makePointMatrixByLocal

- Kind: function
- Signature: (localX, localY, bottomLeft, upperRight)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.minimap_utils.makePositionAndScaleMatrix

- Kind: function
- Signature: (position, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.minimap_utils.makePositionMatrix

- Kind: function
- Signature: (position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.minimap_utils.makeScaleMatrix

- Kind: function
- Signature: (scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.minimap_utils.metersToMinimapPixels

- Kind: function
- Signature: (minSize, maxSize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.minimap_utils.old_div

- Kind: function
- Signature: (a, b)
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

- gui.battle_control.minimap_utils — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.minimap_utils — IMPORTS → Math (Runtime module namespace reference)
- gui.battle_control.minimap_utils — IMPORTS → math (Runtime module namespace reference)
- gui.battle_control.minimap_utils — IMPORTS → math_utils (Runtime module namespace reference)
- gui.battle_control.minimap_utils — IMPORTS → string (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:18Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 5 relationships.
