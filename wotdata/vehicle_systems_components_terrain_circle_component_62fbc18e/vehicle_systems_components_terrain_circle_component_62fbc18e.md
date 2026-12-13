# vehicle_systems.components.terrain_circle_component runtime API

- Module: vehicle_systems.components.terrain_circle_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:25Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### vehicle_systems.components.terrain_circle_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "MIN_OVER_TERRAIN_HEIGHT", 
    "MIN_UPDATE_INTERVAL", 
    "Math", 
    "TerrainCircleComponent", 
    "Vector2", 
    "absolute_import", 
    "g_logger", 
    "logging", 
    "math", 
    "typing"
  ]
}

### vehicle_systems.components.terrain_circle_component.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### vehicle_systems.components.terrain_circle_component.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.CallbackDelayer"
}

### vehicle_systems.components.terrain_circle_component.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.CallbackDelayer"
}

### vehicle_systems.components.terrain_circle_component.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.CallbackDelayer"
}

### vehicle_systems.components.terrain_circle_component.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.CallbackDelayer"
}

### vehicle_systems.components.terrain_circle_component.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.CallbackDelayer"
}

### vehicle_systems.components.terrain_circle_component.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.CallbackDelayer"
}

### vehicle_systems.components.terrain_circle_component.MIN_OVER_TERRAIN_HEIGHT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_systems.components.terrain_circle_component.MIN_UPDATE_INTERVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "CUT_OFF_ANGLE", 
    "_TerrainCircleComponent__attachAreaVisualToModel", 
    "_TerrainCircleComponent__create", 
    "_TerrainCircleComponent__detachAreaVisualFromModel", 
    "_TerrainCircleComponent__getUpdateInterval", 
    "_TerrainCircleComponent__removeMotor", 
    "_TerrainCircleComponent__setMotor", 
    "_TerrainCircleComponent__update", 
    "attach", 
    "configure", 
    "destroy", 
    "detach", 
    "isAttached", 
    "isVisible", 
    "setVisible"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__attachAreaVisualToModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__detachAreaVisualFromModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__getUpdateInterval

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__removeMotor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__setMotor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.attach

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.configure

- Kind: method
- Signature: (self, radius, terrainCircleSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.detach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.isAttached

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.setVisible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent"
}

### vehicle_systems.components.terrain_circle_component.Vector2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### vehicle_systems.components.terrain_circle_component.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

### vehicle_systems.components.terrain_circle_component.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

### vehicle_systems.components.terrain_circle_component.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

### vehicle_systems.components.terrain_circle_component.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

### vehicle_systems.components.terrain_circle_component.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

### vehicle_systems.components.terrain_circle_component.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

### vehicle_systems.components.terrain_circle_component.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

### vehicle_systems.components.terrain_circle_component.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

### vehicle_systems.components.terrain_circle_component.Vector2.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

### vehicle_systems.components.terrain_circle_component.Vector2.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

### vehicle_systems.components.terrain_circle_component.Vector2.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

### vehicle_systems.components.terrain_circle_component.Vector2.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

### vehicle_systems.components.terrain_circle_component.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

### vehicle_systems.components.terrain_circle_component.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

### vehicle_systems.components.terrain_circle_component.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

### vehicle_systems.components.terrain_circle_component.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

### vehicle_systems.components.terrain_circle_component.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

### vehicle_systems.components.terrain_circle_component.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

### vehicle_systems.components.terrain_circle_component.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

### vehicle_systems.components.terrain_circle_component.Vector2.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

### vehicle_systems.components.terrain_circle_component.Vector2.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2"
}

### vehicle_systems.components.terrain_circle_component.g_logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicle_systems.components.terrain_circle_component.CallbackDelayer — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.CallbackDelayer — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.CallbackDelayer — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.CallbackDelayer.delayCallback (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.CallbackDelayer — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.CallbackDelayer.destroy (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.CallbackDelayer — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.CallbackDelayer — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.CallbackDelayer.stopCallback (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__attachAreaVisualToModel (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__create (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__detachAreaVisualFromModel (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__getUpdateInterval (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__removeMotor (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__setMotor (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__update (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.attach (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.configure (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.destroy (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.detach (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.isAttached (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.isVisible (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.setVisible (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.TerrainCircleComponent — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- vehicle_systems.components.terrain_circle_component.Vector2 — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.Vector2.angle (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.Vector2.cross2D (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.Vector2.distSqrTo (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.Vector2.distTo (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.Vector2.dot (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.Vector2.flatDistSqrTo (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.Vector2.flatDistTo (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.Vector2.getVector (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.Vector2.list (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.Vector2.normalise (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.Vector2.scale (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.Vector2.set (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.Vector2.setPitchYaw (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.Vector2.setVector (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.Vector2.signedAngle (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.Vector2.tuple (Runtime class dictionary)
- vehicle_systems.components.terrain_circle_component.Vector2 — DECLARES_PROPERTY → vehicle_systems.components.terrain_circle_component.Vector2.isReference (Runtime property descriptor)
- vehicle_systems.components.terrain_circle_component.Vector2 — DECLARES_PROPERTY → vehicle_systems.components.terrain_circle_component.Vector2.length (Runtime property descriptor)
- vehicle_systems.components.terrain_circle_component.Vector2 — DECLARES_PROPERTY → vehicle_systems.components.terrain_circle_component.Vector2.lengthSquared (Runtime property descriptor)
- vehicle_systems.components.terrain_circle_component.Vector2 — DECLARES_PROPERTY → vehicle_systems.components.terrain_circle_component.Vector2.x (Runtime property descriptor)
- vehicle_systems.components.terrain_circle_component.Vector2 — DECLARES_PROPERTY → vehicle_systems.components.terrain_circle_component.Vector2.y (Runtime property descriptor)
- vehicle_systems.components.terrain_circle_component.Vector2 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- vehicle_systems.components.terrain_circle_component — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_systems.components.terrain_circle_component — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicle_systems.components.terrain_circle_component — IMPORTS → Math (Runtime module namespace reference)
- vehicle_systems.components.terrain_circle_component — IMPORTS → logging (Runtime module namespace reference)
- vehicle_systems.components.terrain_circle_component — IMPORTS → math (Runtime module namespace reference)
- vehicle_systems.components.terrain_circle_component — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:25Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 50 relationships.
