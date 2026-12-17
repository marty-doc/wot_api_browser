# SpaceZones runtime API

- Module: SpaceZones
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:42Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### SpaceZones

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "EnvironmentComponent", 
    "FloraScalePatchComponent", 
    "FloraTintPatchComponent", 
    "HeightmapPatchComponent", 
    "SHPatchComponent"
  ]
}

### SpaceZones.EnvironmentComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### SpaceZones.FloraScalePatchComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### SpaceZones.FloraTintPatchComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### SpaceZones.HeightmapPatchComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "cameraName", 
    "collisionResolveType", 
    "collisionVictims"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### SpaceZones.HeightmapPatchComponent.cameraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpaceZones.HeightmapPatchComponent"
}

### SpaceZones.HeightmapPatchComponent.collisionResolveType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpaceZones.HeightmapPatchComponent"
}

### SpaceZones.HeightmapPatchComponent.collisionVictims

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpaceZones.HeightmapPatchComponent"
}

### SpaceZones.SHPatchComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- SpaceZones.EnvironmentComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- SpaceZones.FloraScalePatchComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- SpaceZones.FloraTintPatchComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- SpaceZones.HeightmapPatchComponent — DECLARES_PROPERTY → SpaceZones.HeightmapPatchComponent.cameraName (Runtime property descriptor)
- SpaceZones.HeightmapPatchComponent — DECLARES_PROPERTY → SpaceZones.HeightmapPatchComponent.collisionResolveType (Runtime property descriptor)
- SpaceZones.HeightmapPatchComponent — DECLARES_PROPERTY → SpaceZones.HeightmapPatchComponent.collisionVictims (Runtime property descriptor)
- SpaceZones.HeightmapPatchComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- SpaceZones.SHPatchComponent — INHERITS → CGF.IComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:42Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
