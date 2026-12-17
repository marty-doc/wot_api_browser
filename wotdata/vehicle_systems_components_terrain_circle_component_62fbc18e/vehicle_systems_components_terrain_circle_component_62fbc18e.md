# vehicle_systems.components.terrain_circle_component runtime API

- Module: vehicle_systems.components.terrain_circle_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:19Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### vehicle_systems.components.terrain_circle_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "attribute_count": 6, 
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
  "owner_class": "vehicle_systems.components.terrain_circle_component.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### vehicle_systems.components.terrain_circle_component.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.terrain_circle_component.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### vehicle_systems.components.terrain_circle_component.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.terrain_circle_component.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.terrain_circle_component.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 15, 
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
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__detachAreaVisualFromModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__getUpdateInterval

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__removeMotor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__setMotor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent._TerrainCircleComponent__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.attach

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.configure

- Kind: method
- Signature: (self, radius, terrainCircleSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "radius", 
      "terrainCircleSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.detach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.isAttached

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.terrain_circle_component.TerrainCircleComponent.setVisible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.TerrainCircleComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/vehicle_systems/components/terrain_circle_component.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.terrain_circle_component.Vector2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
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
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### vehicle_systems.components.terrain_circle_component.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### vehicle_systems.components.terrain_circle_component.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### vehicle_systems.components.terrain_circle_component.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### vehicle_systems.components.terrain_circle_component.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### vehicle_systems.components.terrain_circle_component.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### vehicle_systems.components.terrain_circle_component.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### vehicle_systems.components.terrain_circle_component.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector2) -> Vector2\n", 
    "kind": "native_callable"
  }
}

### vehicle_systems.components.terrain_circle_component.Vector2.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector2) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector2) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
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
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector2) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### vehicle_systems.components.terrain_circle_component.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector2) -> None\n", 
    "kind": "native_callable"
  }
}

### vehicle_systems.components.terrain_circle_component.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector2, arg0: float) -> Vector2\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### vehicle_systems.components.terrain_circle_component.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector2, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### vehicle_systems.components.terrain_circle_component.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### vehicle_systems.components.terrain_circle_component.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector2, arg0: Vector2) -> bool\n", 
    "kind": "native_callable"
  }
}

### vehicle_systems.components.terrain_circle_component.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### vehicle_systems.components.terrain_circle_component.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "vehicle_systems.components.terrain_circle_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector2) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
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
- vehicle_systems.components.terrain_circle_component.Vector2 — DECLARES_METHOD → vehicle_systems.components.terrain_circle_component.Vector2.isFinite (Runtime class dictionary)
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

- 2026-12-17T13:14:19Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 51 relationships.
