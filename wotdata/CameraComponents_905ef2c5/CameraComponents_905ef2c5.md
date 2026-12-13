# CameraComponents runtime API

- Module: CameraComponents
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:09Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### CameraComponents

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "ActiveCameraComponent", 
    "CUBIC_IN", 
    "CUBIC_INOUT", 
    "CUBIC_OUT", 
    "CameraComponent", 
    "CameraComponentSystem", 
    "CameraFlightComponent", 
    "DofComponent", 
    "EXPO_IN", 
    "EXPO_INOUT", 
    "EXPO_OUT", 
    "EaseType", 
    "FovComponent", 
    "IdleComponent", 
    "LINEAR", 
    "OrbitComponent", 
    "ParallaxComponent", 
    "QUINT_IN", 
    "QUINT_INOUT", 
    "QUINT_OUT", 
    "SQUARE_IN", 
    "SQUARE_INOUT", 
    "SQUARE_OUT", 
    "ShiftComponent"
  ]
}

### CameraComponents.ActiveCameraComponent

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

### CameraComponents.CameraComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "fluency", 
    "name", 
    "rotationSensitivity", 
    "zoomSensitivity"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### CameraComponents.CameraComponent.fluency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.CameraComponent"
}

### CameraComponents.CameraComponent.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.CameraComponent"
}

### CameraComponents.CameraComponent.rotationSensitivity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.CameraComponent"
}

### CameraComponents.CameraComponent.zoomSensitivity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.CameraComponent"
}

### CameraComponents.CameraComponentSystem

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

### CameraComponents.CameraFlightComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "cameraName", 
    "duration", 
    "easing", 
    "motionBlur", 
    "points"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### CameraComponents.CameraFlightComponent.cameraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.CameraFlightComponent"
}

### CameraComponents.CameraFlightComponent.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.CameraFlightComponent"
}

### CameraComponents.CameraFlightComponent.easing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.CameraFlightComponent"
}

### CameraComponents.CameraFlightComponent.motionBlur

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.CameraFlightComponent"
}

### CameraComponents.CameraFlightComponent.points

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.CameraFlightComponent"
}

### CameraComponents.DofComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "farDist", 
    "farStart", 
    "nearDist", 
    "nearStart"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### CameraComponents.DofComponent.farDist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.DofComponent"
}

### CameraComponents.DofComponent.farStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.DofComponent"
}

### CameraComponents.DofComponent.nearDist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.DofComponent"
}

### CameraComponents.DofComponent.nearStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.DofComponent"
}

### CameraComponents.EaseType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  CUBIC_IN

  EXPO_IN

  SQUARE_OUT

  SQUARE_INOUT

  QUINT_IN

  LINEAR

  QUINT_INOUT

  CUBIC_INOUT

  EXPO_INOUT

  CUBIC_OUT

  QUINT_OUT

  SQUARE_IN

  EXPO_OUT

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "CUBIC_IN", 
    "CUBIC_INOUT", 
    "CUBIC_OUT", 
    "EXPO_IN", 
    "EXPO_INOUT", 
    "EXPO_OUT", 
    "LINEAR", 
    "QUINT_IN", 
    "QUINT_INOUT", 
    "QUINT_OUT", 
    "SQUARE_IN", 
    "SQUARE_INOUT", 
    "SQUARE_OUT", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### CameraComponents.EaseType.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.EaseType"
}

### CameraComponents.FovComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### CameraComponents.FovComponent.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.FovComponent"
}

### CameraComponents.IdleComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "distLimits", 
    "distPeriod", 
    "easingInTime", 
    "pitchLimits", 
    "pitchPeriod", 
    "yawPeriod"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### CameraComponents.IdleComponent.distLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.IdleComponent"
}

### CameraComponents.IdleComponent.distPeriod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.IdleComponent"
}

### CameraComponents.IdleComponent.easingInTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.IdleComponent"
}

### CameraComponents.IdleComponent.pitchLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.IdleComponent"
}

### CameraComponents.IdleComponent.pitchPeriod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.IdleComponent"
}

### CameraComponents.IdleComponent.yawPeriod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.IdleComponent"
}

### CameraComponents.OrbitComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "currentDist", 
    "currentPitch", 
    "currentYaw", 
    "distLimits", 
    "pitchLimits", 
    "yawLimits"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### CameraComponents.OrbitComponent.currentDist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.OrbitComponent"
}

### CameraComponents.OrbitComponent.currentPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.OrbitComponent"
}

### CameraComponents.OrbitComponent.currentYaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.OrbitComponent"
}

### CameraComponents.OrbitComponent.distLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.OrbitComponent"
}

### CameraComponents.OrbitComponent.pitchLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.OrbitComponent"
}

### CameraComponents.OrbitComponent.yawLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.OrbitComponent"
}

### CameraComponents.ParallaxComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "angelsDelta", 
    "distanceDelta", 
    "smoothing"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### CameraComponents.ParallaxComponent.angelsDelta

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.ParallaxComponent"
}

### CameraComponents.ParallaxComponent.distanceDelta

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.ParallaxComponent"
}

### CameraComponents.ParallaxComponent.smoothing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.ParallaxComponent"
}

### CameraComponents.ShiftComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "pivotHalfTimeMultiplier", 
    "shiftPivotDistances", 
    "shiftPivotLows"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### CameraComponents.ShiftComponent.pivotHalfTimeMultiplier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.ShiftComponent"
}

### CameraComponents.ShiftComponent.shiftPivotDistances

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.ShiftComponent"
}

### CameraComponents.ShiftComponent.shiftPivotLows

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CameraComponents.ShiftComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- CameraComponents.ActiveCameraComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- CameraComponents.CameraComponentSystem — INHERITS → CGF.ISystem (Runtime class __bases__)
- CameraComponents.CameraComponent — DECLARES_PROPERTY → CameraComponents.CameraComponent.fluency (Runtime property descriptor)
- CameraComponents.CameraComponent — DECLARES_PROPERTY → CameraComponents.CameraComponent.name (Runtime property descriptor)
- CameraComponents.CameraComponent — DECLARES_PROPERTY → CameraComponents.CameraComponent.rotationSensitivity (Runtime property descriptor)
- CameraComponents.CameraComponent — DECLARES_PROPERTY → CameraComponents.CameraComponent.zoomSensitivity (Runtime property descriptor)
- CameraComponents.CameraComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- CameraComponents.CameraFlightComponent — DECLARES_PROPERTY → CameraComponents.CameraFlightComponent.cameraName (Runtime property descriptor)
- CameraComponents.CameraFlightComponent — DECLARES_PROPERTY → CameraComponents.CameraFlightComponent.duration (Runtime property descriptor)
- CameraComponents.CameraFlightComponent — DECLARES_PROPERTY → CameraComponents.CameraFlightComponent.easing (Runtime property descriptor)
- CameraComponents.CameraFlightComponent — DECLARES_PROPERTY → CameraComponents.CameraFlightComponent.motionBlur (Runtime property descriptor)
- CameraComponents.CameraFlightComponent — DECLARES_PROPERTY → CameraComponents.CameraFlightComponent.points (Runtime property descriptor)
- CameraComponents.CameraFlightComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- CameraComponents.DofComponent — DECLARES_PROPERTY → CameraComponents.DofComponent.farDist (Runtime property descriptor)
- CameraComponents.DofComponent — DECLARES_PROPERTY → CameraComponents.DofComponent.farStart (Runtime property descriptor)
- CameraComponents.DofComponent — DECLARES_PROPERTY → CameraComponents.DofComponent.nearDist (Runtime property descriptor)
- CameraComponents.DofComponent — DECLARES_PROPERTY → CameraComponents.DofComponent.nearStart (Runtime property descriptor)
- CameraComponents.DofComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- CameraComponents.EaseType — DECLARES_PROPERTY → CameraComponents.EaseType.name (Runtime property descriptor)
- CameraComponents.EaseType — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- CameraComponents.FovComponent — DECLARES_PROPERTY → CameraComponents.FovComponent.value (Runtime property descriptor)
- CameraComponents.FovComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- CameraComponents.IdleComponent — DECLARES_PROPERTY → CameraComponents.IdleComponent.distLimits (Runtime property descriptor)
- CameraComponents.IdleComponent — DECLARES_PROPERTY → CameraComponents.IdleComponent.distPeriod (Runtime property descriptor)
- CameraComponents.IdleComponent — DECLARES_PROPERTY → CameraComponents.IdleComponent.easingInTime (Runtime property descriptor)
- CameraComponents.IdleComponent — DECLARES_PROPERTY → CameraComponents.IdleComponent.pitchLimits (Runtime property descriptor)
- CameraComponents.IdleComponent — DECLARES_PROPERTY → CameraComponents.IdleComponent.pitchPeriod (Runtime property descriptor)
- CameraComponents.IdleComponent — DECLARES_PROPERTY → CameraComponents.IdleComponent.yawPeriod (Runtime property descriptor)
- CameraComponents.IdleComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- CameraComponents.OrbitComponent — DECLARES_PROPERTY → CameraComponents.OrbitComponent.currentDist (Runtime property descriptor)
- CameraComponents.OrbitComponent — DECLARES_PROPERTY → CameraComponents.OrbitComponent.currentPitch (Runtime property descriptor)
- CameraComponents.OrbitComponent — DECLARES_PROPERTY → CameraComponents.OrbitComponent.currentYaw (Runtime property descriptor)
- CameraComponents.OrbitComponent — DECLARES_PROPERTY → CameraComponents.OrbitComponent.distLimits (Runtime property descriptor)
- CameraComponents.OrbitComponent — DECLARES_PROPERTY → CameraComponents.OrbitComponent.pitchLimits (Runtime property descriptor)
- CameraComponents.OrbitComponent — DECLARES_PROPERTY → CameraComponents.OrbitComponent.yawLimits (Runtime property descriptor)
- CameraComponents.OrbitComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- CameraComponents.ParallaxComponent — DECLARES_PROPERTY → CameraComponents.ParallaxComponent.angelsDelta (Runtime property descriptor)
- CameraComponents.ParallaxComponent — DECLARES_PROPERTY → CameraComponents.ParallaxComponent.distanceDelta (Runtime property descriptor)
- CameraComponents.ParallaxComponent — DECLARES_PROPERTY → CameraComponents.ParallaxComponent.smoothing (Runtime property descriptor)
- CameraComponents.ParallaxComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- CameraComponents.ShiftComponent — DECLARES_PROPERTY → CameraComponents.ShiftComponent.pivotHalfTimeMultiplier (Runtime property descriptor)
- CameraComponents.ShiftComponent — DECLARES_PROPERTY → CameraComponents.ShiftComponent.shiftPivotDistances (Runtime property descriptor)
- CameraComponents.ShiftComponent — DECLARES_PROPERTY → CameraComponents.ShiftComponent.shiftPivotLows (Runtime property descriptor)
- CameraComponents.ShiftComponent — INHERITS → CGF.IComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:21Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 44 relationships.
