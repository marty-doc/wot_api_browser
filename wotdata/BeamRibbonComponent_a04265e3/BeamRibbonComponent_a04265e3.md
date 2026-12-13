# BeamRibbonComponent runtime API

- Module: BeamRibbonComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:05Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### BeamRibbonComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BeamRibbonAvoidanceType", 
    "BeamRibbonComponent"
  ]
}

### BeamRibbonComponent.BeamRibbonAvoidanceType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  Terrain

  None

  TerrainAndStaticObstacles

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "None", 
    "Terrain", 
    "TerrainAndStaticObstacles", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### BeamRibbonComponent.BeamRibbonAvoidanceType.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BeamRibbonComponent.BeamRibbonAvoidanceType"
}

### BeamRibbonComponent.BeamRibbonComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "lifetime", 
    "prevUpdateTime", 
    "target"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### BeamRibbonComponent.BeamRibbonComponent.lifetime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BeamRibbonComponent.BeamRibbonComponent"
}

### BeamRibbonComponent.BeamRibbonComponent.prevUpdateTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "BeamRibbonComponent.BeamRibbonComponent"
}

### BeamRibbonComponent.BeamRibbonComponent.target

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "BeamRibbonComponent.BeamRibbonComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- BeamRibbonComponent.BeamRibbonAvoidanceType — DECLARES_PROPERTY → BeamRibbonComponent.BeamRibbonAvoidanceType.name (Runtime property descriptor)
- BeamRibbonComponent.BeamRibbonAvoidanceType — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- BeamRibbonComponent.BeamRibbonComponent — DECLARES_PROPERTY → BeamRibbonComponent.BeamRibbonComponent.lifetime (Runtime property descriptor)
- BeamRibbonComponent.BeamRibbonComponent — DECLARES_PROPERTY → BeamRibbonComponent.BeamRibbonComponent.prevUpdateTime (Runtime property descriptor)
- BeamRibbonComponent.BeamRibbonComponent — DECLARES_PROPERTY → BeamRibbonComponent.BeamRibbonComponent.target (Runtime property descriptor)
- BeamRibbonComponent.BeamRibbonComponent — INHERITS → CGF.IComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:17Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
