# GpuDecals runtime API

- Module: GpuDecals
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:51Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### GpuDecals

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "AnimationConfig", 
    "AnimationMask", 
    "ApplyMask", 
    "EmissionConfig", 
    "EmissionType", 
    "GeneralConfig", 
    "GpuDecalComponent", 
    "GpuDecalLinkerComponent", 
    "GpuDecalsReceiverComponent", 
    "GpuDecalsReceiverComponentSystem", 
    "INVALID_BLOCK_IDX", 
    "INVALID_DECAL_IDX", 
    "InfluenceMask", 
    "MapsConfig", 
    "ParallaxConfig", 
    "ProjectionType"
  ]
}

### GpuDecals.AnimationConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "animationMask", 
    "count", 
    "duration", 
    "enabled", 
    "grid"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GpuDecals.AnimationConfig.animationMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GpuDecals.AnimationConfig"
}

### GpuDecals.AnimationConfig.count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GpuDecals.AnimationConfig"
}

### GpuDecals.AnimationConfig.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GpuDecals.AnimationConfig"
}

### GpuDecals.AnimationConfig.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GpuDecals.AnimationConfig"
}

### GpuDecals.AnimationConfig.grid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GpuDecals.AnimationConfig"
}

### GpuDecals.AnimationMask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  ALL

  NONE

  TEMPERATURE

  NORMAL

  GLOSS_METALLIC

  EMISSIVE

  ALBEDO

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ALBEDO", 
    "ALL", 
    "EMISSIVE", 
    "GLOSS_METALLIC", 
    "NONE", 
    "NORMAL", 
    "TEMPERATURE", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GpuDecals.AnimationMask.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GpuDecals.AnimationMask"
}

### GpuDecals.ApplyMask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  BAKED_AO

  NONE

  ALL

  NORMAL

  EMISSIVE

  GLOSS

  ALBEDO

  METALLIC

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ALBEDO", 
    "ALL", 
    "BAKED_AO", 
    "EMISSIVE", 
    "GLOSS", 
    "METALLIC", 
    "NONE", 
    "NORMAL", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GpuDecals.ApplyMask.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GpuDecals.ApplyMask"
}

### GpuDecals.EmissionConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "attenuationFactor", 
    "emissionType", 
    "enabled", 
    "power"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GpuDecals.EmissionConfig.attenuationFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GpuDecals.EmissionConfig"
}

### GpuDecals.EmissionConfig.emissionType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GpuDecals.EmissionConfig"
}

### GpuDecals.EmissionConfig.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GpuDecals.EmissionConfig"
}

### GpuDecals.EmissionConfig.power

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GpuDecals.EmissionConfig"
}

### GpuDecals.EmissionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  COLOR

  TEMPERATURE

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "COLOR", 
    "TEMPERATURE", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GpuDecals.EmissionType.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GpuDecals.EmissionType"
}

### GpuDecals.GeneralConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "applyMask", 
    "compoundOverlay", 
    "cutoffAngle", 
    "influenceMask", 
    "projectionType", 
    "tintColor"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GpuDecals.GeneralConfig.applyMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GpuDecals.GeneralConfig"
}

### GpuDecals.GeneralConfig.compoundOverlay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GpuDecals.GeneralConfig"
}

### GpuDecals.GeneralConfig.cutoffAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GpuDecals.GeneralConfig"
}

### GpuDecals.GeneralConfig.influenceMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GpuDecals.GeneralConfig"
}

### GpuDecals.GeneralConfig.projectionType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GpuDecals.GeneralConfig"
}

### GpuDecals.GeneralConfig.tintColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GpuDecals.GeneralConfig"
}

### GpuDecals.GpuDecalComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "animationConfig", 
    "emissionConfig", 
    "generalConfig", 
    "mapsConfig"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GpuDecals.GpuDecalComponent.animationConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GpuDecals.GpuDecalComponent"
}

### GpuDecals.GpuDecalComponent.emissionConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GpuDecals.GpuDecalComponent"
}

### GpuDecals.GpuDecalComponent.generalConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GpuDecals.GpuDecalComponent"
}

### GpuDecals.GpuDecalComponent.mapsConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GpuDecals.GpuDecalComponent"
}

### GpuDecals.GpuDecalLinkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GpuDecals.GpuDecalsReceiverComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "blockIdx"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### GpuDecals.GpuDecalsReceiverComponent.blockIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GpuDecals.GpuDecalsReceiverComponent"
}

### GpuDecals.GpuDecalsReceiverComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.ISystem"
  ]
}

### GpuDecals.InfluenceMask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  NONE

  FLORA

  STATIC

  TERRAIN

  DYNAMIC

  TREE

  ALL

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ALL", 
    "DYNAMIC", 
    "FLORA", 
    "NONE", 
    "STATIC", 
    "TERRAIN", 
    "TREE", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GpuDecals.InfluenceMask.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GpuDecals.InfluenceMask"
}

### GpuDecals.MapsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "albedo", 
    "emissive", 
    "glossMetallic", 
    "normal", 
    "temperature"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GpuDecals.MapsConfig.albedo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GpuDecals.MapsConfig"
}

### GpuDecals.MapsConfig.emissive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GpuDecals.MapsConfig"
}

### GpuDecals.MapsConfig.glossMetallic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GpuDecals.MapsConfig"
}

### GpuDecals.MapsConfig.normal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GpuDecals.MapsConfig"
}

### GpuDecals.MapsConfig.temperature

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GpuDecals.MapsConfig"
}

### GpuDecals.ParallaxConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "amplitude", 
    "enabled", 
    "offset"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GpuDecals.ParallaxConfig.amplitude

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GpuDecals.ParallaxConfig"
}

### GpuDecals.ParallaxConfig.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GpuDecals.ParallaxConfig"
}

### GpuDecals.ParallaxConfig.offset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "GpuDecals.ParallaxConfig"
}

### GpuDecals.ProjectionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  ORTHONORMAL

  CYLINDRICAL

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CYLINDRICAL", 
    "ORTHONORMAL", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### GpuDecals.ProjectionType.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GpuDecals.ProjectionType"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- GpuDecals.AnimationConfig — DECLARES_PROPERTY → GpuDecals.AnimationConfig.animationMask (Runtime property descriptor)
- GpuDecals.AnimationConfig — DECLARES_PROPERTY → GpuDecals.AnimationConfig.count (Runtime property descriptor)
- GpuDecals.AnimationConfig — DECLARES_PROPERTY → GpuDecals.AnimationConfig.duration (Runtime property descriptor)
- GpuDecals.AnimationConfig — DECLARES_PROPERTY → GpuDecals.AnimationConfig.enabled (Runtime property descriptor)
- GpuDecals.AnimationConfig — DECLARES_PROPERTY → GpuDecals.AnimationConfig.grid (Runtime property descriptor)
- GpuDecals.AnimationConfig — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GpuDecals.AnimationMask — DECLARES_PROPERTY → GpuDecals.AnimationMask.name (Runtime property descriptor)
- GpuDecals.AnimationMask — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GpuDecals.ApplyMask — DECLARES_PROPERTY → GpuDecals.ApplyMask.name (Runtime property descriptor)
- GpuDecals.ApplyMask — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GpuDecals.EmissionConfig — DECLARES_PROPERTY → GpuDecals.EmissionConfig.attenuationFactor (Runtime property descriptor)
- GpuDecals.EmissionConfig — DECLARES_PROPERTY → GpuDecals.EmissionConfig.emissionType (Runtime property descriptor)
- GpuDecals.EmissionConfig — DECLARES_PROPERTY → GpuDecals.EmissionConfig.enabled (Runtime property descriptor)
- GpuDecals.EmissionConfig — DECLARES_PROPERTY → GpuDecals.EmissionConfig.power (Runtime property descriptor)
- GpuDecals.EmissionConfig — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GpuDecals.EmissionType — DECLARES_PROPERTY → GpuDecals.EmissionType.name (Runtime property descriptor)
- GpuDecals.EmissionType — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GpuDecals.GeneralConfig — DECLARES_PROPERTY → GpuDecals.GeneralConfig.applyMask (Runtime property descriptor)
- GpuDecals.GeneralConfig — DECLARES_PROPERTY → GpuDecals.GeneralConfig.compoundOverlay (Runtime property descriptor)
- GpuDecals.GeneralConfig — DECLARES_PROPERTY → GpuDecals.GeneralConfig.cutoffAngle (Runtime property descriptor)
- GpuDecals.GeneralConfig — DECLARES_PROPERTY → GpuDecals.GeneralConfig.influenceMask (Runtime property descriptor)
- GpuDecals.GeneralConfig — DECLARES_PROPERTY → GpuDecals.GeneralConfig.projectionType (Runtime property descriptor)
- GpuDecals.GeneralConfig — DECLARES_PROPERTY → GpuDecals.GeneralConfig.tintColor (Runtime property descriptor)
- GpuDecals.GeneralConfig — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GpuDecals.GpuDecalComponent — DECLARES_PROPERTY → GpuDecals.GpuDecalComponent.animationConfig (Runtime property descriptor)
- GpuDecals.GpuDecalComponent — DECLARES_PROPERTY → GpuDecals.GpuDecalComponent.emissionConfig (Runtime property descriptor)
- GpuDecals.GpuDecalComponent — DECLARES_PROPERTY → GpuDecals.GpuDecalComponent.generalConfig (Runtime property descriptor)
- GpuDecals.GpuDecalComponent — DECLARES_PROPERTY → GpuDecals.GpuDecalComponent.mapsConfig (Runtime property descriptor)
- GpuDecals.GpuDecalComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GpuDecals.GpuDecalLinkerComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GpuDecals.GpuDecalsReceiverComponentSystem — INHERITS → CGF.ISystem (Runtime class __bases__)
- GpuDecals.GpuDecalsReceiverComponent — DECLARES_PROPERTY → GpuDecals.GpuDecalsReceiverComponent.blockIdx (Runtime property descriptor)
- GpuDecals.GpuDecalsReceiverComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- GpuDecals.InfluenceMask — DECLARES_PROPERTY → GpuDecals.InfluenceMask.name (Runtime property descriptor)
- GpuDecals.InfluenceMask — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GpuDecals.MapsConfig — DECLARES_PROPERTY → GpuDecals.MapsConfig.albedo (Runtime property descriptor)
- GpuDecals.MapsConfig — DECLARES_PROPERTY → GpuDecals.MapsConfig.emissive (Runtime property descriptor)
- GpuDecals.MapsConfig — DECLARES_PROPERTY → GpuDecals.MapsConfig.glossMetallic (Runtime property descriptor)
- GpuDecals.MapsConfig — DECLARES_PROPERTY → GpuDecals.MapsConfig.normal (Runtime property descriptor)
- GpuDecals.MapsConfig — DECLARES_PROPERTY → GpuDecals.MapsConfig.temperature (Runtime property descriptor)
- GpuDecals.MapsConfig — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GpuDecals.ParallaxConfig — DECLARES_PROPERTY → GpuDecals.ParallaxConfig.amplitude (Runtime property descriptor)
- GpuDecals.ParallaxConfig — DECLARES_PROPERTY → GpuDecals.ParallaxConfig.enabled (Runtime property descriptor)
- GpuDecals.ParallaxConfig — DECLARES_PROPERTY → GpuDecals.ParallaxConfig.offset (Runtime property descriptor)
- GpuDecals.ParallaxConfig — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- GpuDecals.ProjectionType — DECLARES_PROPERTY → GpuDecals.ProjectionType.name (Runtime property descriptor)
- GpuDecals.ProjectionType — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:51Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 47 relationships.
