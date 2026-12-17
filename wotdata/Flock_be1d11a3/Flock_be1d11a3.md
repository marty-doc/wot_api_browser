# Flock runtime API

- Module: Flock
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:46Z
- Symbols: 63
- Resources: 0

## Runtime symbols

### Flock

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AnimationSequence", 
    "BigWorld", 
    "DebugGizmo", 
    "DebugLine", 
    "DebugPolyLine", 
    "ENVIRONMENT_EFFECTS_CONFIG_FILE", 
    "Flock", 
    "FlockLike", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "Math", 
    "ResMgr", 
    "SoundGroups", 
    "Vector3", 
    "_addModelToScene", 
    "_delModelFromScene", 
    "absolute_import", 
    "division", 
    "math", 
    "math_utils", 
    "random", 
    "xrange"
  ]
}

### Flock.DebugGizmo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "attachTo", 
    "attachToMatrix", 
    "attachToPosition", 
    "setMatrix", 
    "visible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Flock.DebugGizmo.attachTo

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Flock.DebugGizmo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Flock.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Flock.DebugGizmo.attachToMatrix

- Kind: method
- Signature: (self, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Flock.DebugGizmo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "matrix"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Flock.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Flock.DebugGizmo.attachToPosition

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Flock.DebugGizmo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Flock.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Flock.DebugGizmo.setMatrix

- Kind: method
- Signature: (self, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Flock.DebugGizmo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "matrix"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Flock.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Flock.DebugGizmo.visible

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Flock.DebugGizmo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "show"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Flock.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Flock.DebugLine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_setThickness", 
    "set", 
    "thickness"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Flock.DebugLine._setThickness

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Flock.DebugLine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Flock.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Flock.DebugLine.set

- Kind: method
- Signature: (self, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Flock.DebugLine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "start", 
      "end"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Flock.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Flock.DebugLine.thickness

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Flock.DebugLine"
}

### Flock.DebugPolyLine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "set"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Flock.DebugPolyLine.set

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Flock.DebugPolyLine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Flock.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Flock.ENVIRONMENT_EFFECTS_CONFIG_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### Flock.Flock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CIRCLE_FLIGHT_ABOVE", 
    "CIRCLE_FLIGHT_PROBABILITY", 
    "HEIGHT_CHANGE_DECISION_COUNT", 
    "HEIGHT_CHANGE_SPEED_MULTIPLIER", 
    "HEIGHT_DISPERSION_CORRIDOR", 
    "STRATEGY_FLY_AROUND_CCW", 
    "STRATEGY_FLY_AROUND_CW", 
    "STRATEGY_USUAL_FLY", 
    "_Flock__SoundNames", 
    "_Flock__doAroundCenterFly", 
    "_Flock__doUsualFly", 
    "_Flock__makeDecision", 
    "_Flock__setupFlyAroundCenter", 
    "boidsLanded", 
    "name", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "prerequisites", 
    "set_state"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "Flock.FlockLike"
  ]
}

### Flock.Flock._Flock__doAroundCenterFly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Flock.Flock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Flock.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Flock.Flock._Flock__doUsualFly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Flock.Flock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Flock.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Flock.Flock._Flock__makeDecision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Flock.Flock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Flock.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Flock.Flock._Flock__setupFlyAroundCenter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Flock.Flock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Flock.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Flock.Flock.boidsLanded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Flock.Flock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Flock.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Flock.Flock.name

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Flock.Flock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Flock.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Flock.Flock.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Flock.Flock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Flock.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Flock.Flock.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Flock.Flock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Flock.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Flock.Flock.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Flock.Flock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Flock.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Flock.Flock.set_state

- Kind: method
- Signature: (self, oldState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Flock.Flock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "oldState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Flock.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Flock.FlockLike

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "MAX_DIST_SQ", 
    "_FlockLike__SoundNames", 
    "_addSound", 
    "_delSound", 
    "_getModelsToLoad", 
    "_loadModels", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Flock.FlockLike._addSound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Flock.FlockLike", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "soundName"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Flock.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Flock.FlockLike._delSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Flock.FlockLike", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Flock.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Flock.FlockLike._getModelsToLoad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Flock.FlockLike", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Flock.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Flock.FlockLike._loadModels

- Kind: method
- Signature: (self, prereqs, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Flock.FlockLike", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prereqs", 
      "spaceID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Flock.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Flock.FlockLike.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Flock.FlockLike", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Flock.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Flock.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Flock.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### Flock.Vector3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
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
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Flock.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "Flock.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### Flock.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "Flock.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### Flock.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "Flock.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### Flock.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "Flock.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### Flock.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "Flock.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### Flock.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "Flock.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### Flock.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "Flock.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### Flock.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "Flock.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### Flock.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "Flock.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### Flock.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "Flock.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### Flock.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "Flock.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### Flock.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "Flock.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### Flock.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "Flock.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### Flock.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "Flock.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### Flock.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "Flock.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### Flock.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "Flock.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### Flock.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "Flock.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### Flock.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "Flock.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### Flock.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Flock.Vector3"
}

### Flock._addModelToScene

- Kind: function
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "model"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Flock.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Flock._delModelFromScene

- Kind: function
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "model"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Flock.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Flock.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 0, 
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

- Flock.DebugGizmo — DECLARES_METHOD → Flock.DebugGizmo.attachTo (Runtime class dictionary)
- Flock.DebugGizmo — DECLARES_METHOD → Flock.DebugGizmo.attachToMatrix (Runtime class dictionary)
- Flock.DebugGizmo — DECLARES_METHOD → Flock.DebugGizmo.attachToPosition (Runtime class dictionary)
- Flock.DebugGizmo — DECLARES_METHOD → Flock.DebugGizmo.setMatrix (Runtime class dictionary)
- Flock.DebugGizmo — DECLARES_METHOD → Flock.DebugGizmo.visible (Runtime class dictionary)
- Flock.DebugGizmo — INHERITS → __builtin__.object (Runtime class __bases__)
- Flock.DebugLine — DECLARES_METHOD → Flock.DebugLine._setThickness (Runtime class dictionary)
- Flock.DebugLine — DECLARES_METHOD → Flock.DebugLine.set (Runtime class dictionary)
- Flock.DebugLine — DECLARES_PROPERTY → Flock.DebugLine.thickness (Runtime property descriptor)
- Flock.DebugLine — INHERITS → __builtin__.object (Runtime class __bases__)
- Flock.DebugPolyLine — DECLARES_METHOD → Flock.DebugPolyLine.set (Runtime class dictionary)
- Flock.DebugPolyLine — INHERITS → __builtin__.object (Runtime class __bases__)
- Flock.FlockLike — DECLARES_METHOD → Flock.FlockLike._addSound (Runtime class dictionary)
- Flock.FlockLike — DECLARES_METHOD → Flock.FlockLike._delSound (Runtime class dictionary)
- Flock.FlockLike — DECLARES_METHOD → Flock.FlockLike._getModelsToLoad (Runtime class dictionary)
- Flock.FlockLike — DECLARES_METHOD → Flock.FlockLike._loadModels (Runtime class dictionary)
- Flock.FlockLike — DECLARES_METHOD → Flock.FlockLike.destroy (Runtime class dictionary)
- Flock.FlockLike — INHERITS → __builtin__.object (Runtime class __bases__)
- Flock.Flock — DECLARES_METHOD → Flock.Flock._Flock__doAroundCenterFly (Runtime class dictionary)
- Flock.Flock — DECLARES_METHOD → Flock.Flock._Flock__doUsualFly (Runtime class dictionary)
- Flock.Flock — DECLARES_METHOD → Flock.Flock._Flock__makeDecision (Runtime class dictionary)
- Flock.Flock — DECLARES_METHOD → Flock.Flock._Flock__setupFlyAroundCenter (Runtime class dictionary)
- Flock.Flock — DECLARES_METHOD → Flock.Flock.boidsLanded (Runtime class dictionary)
- Flock.Flock — DECLARES_METHOD → Flock.Flock.name (Runtime class dictionary)
- Flock.Flock — DECLARES_METHOD → Flock.Flock.onEnterWorld (Runtime class dictionary)
- Flock.Flock — DECLARES_METHOD → Flock.Flock.onLeaveWorld (Runtime class dictionary)
- Flock.Flock — DECLARES_METHOD → Flock.Flock.prerequisites (Runtime class dictionary)
- Flock.Flock — DECLARES_METHOD → Flock.Flock.set_state (Runtime class dictionary)
- Flock.Flock — INHERITS → BigWorld.Entity (Runtime class __bases__)
- Flock.Flock — INHERITS → Flock.FlockLike (Runtime class __bases__)
- Flock.Vector3 — DECLARES_METHOD → Flock.Vector3.angle (Runtime class dictionary)
- Flock.Vector3 — DECLARES_METHOD → Flock.Vector3.cross2D (Runtime class dictionary)
- Flock.Vector3 — DECLARES_METHOD → Flock.Vector3.distSqrTo (Runtime class dictionary)
- Flock.Vector3 — DECLARES_METHOD → Flock.Vector3.distTo (Runtime class dictionary)
- Flock.Vector3 — DECLARES_METHOD → Flock.Vector3.dot (Runtime class dictionary)
- Flock.Vector3 — DECLARES_METHOD → Flock.Vector3.flatDistSqrTo (Runtime class dictionary)
- Flock.Vector3 — DECLARES_METHOD → Flock.Vector3.flatDistTo (Runtime class dictionary)
- Flock.Vector3 — DECLARES_METHOD → Flock.Vector3.getVector (Runtime class dictionary)
- Flock.Vector3 — DECLARES_METHOD → Flock.Vector3.isFinite (Runtime class dictionary)
- Flock.Vector3 — DECLARES_METHOD → Flock.Vector3.isZero (Runtime class dictionary)
- Flock.Vector3 — DECLARES_METHOD → Flock.Vector3.list (Runtime class dictionary)
- Flock.Vector3 — DECLARES_METHOD → Flock.Vector3.normalise (Runtime class dictionary)
- Flock.Vector3 — DECLARES_METHOD → Flock.Vector3.scale (Runtime class dictionary)
- Flock.Vector3 — DECLARES_METHOD → Flock.Vector3.set (Runtime class dictionary)
- Flock.Vector3 — DECLARES_METHOD → Flock.Vector3.setPitchYaw (Runtime class dictionary)
- Flock.Vector3 — DECLARES_METHOD → Flock.Vector3.setVector (Runtime class dictionary)
- Flock.Vector3 — DECLARES_METHOD → Flock.Vector3.signedAngle (Runtime class dictionary)
- Flock.Vector3 — DECLARES_METHOD → Flock.Vector3.tuple (Runtime class dictionary)
- Flock.Vector3 — DECLARES_PROPERTY → Flock.Vector3.isReference (Runtime property descriptor)
- Flock.Vector3 — DECLARES_PROPERTY → Flock.Vector3.length (Runtime property descriptor)
- Flock.Vector3 — DECLARES_PROPERTY → Flock.Vector3.lengthSquared (Runtime property descriptor)
- Flock.Vector3 — DECLARES_PROPERTY → Flock.Vector3.pitch (Runtime property descriptor)
- Flock.Vector3 — DECLARES_PROPERTY → Flock.Vector3.x (Runtime property descriptor)
- Flock.Vector3 — DECLARES_PROPERTY → Flock.Vector3.y (Runtime property descriptor)
- Flock.Vector3 — DECLARES_PROPERTY → Flock.Vector3.yaw (Runtime property descriptor)
- Flock.Vector3 — DECLARES_PROPERTY → Flock.Vector3.z (Runtime property descriptor)
- Flock.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Flock.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- Flock — IMPORTS → AnimationSequence (Runtime module namespace reference)
- Flock — IMPORTS → BigWorld (Runtime module namespace reference)
- Flock — IMPORTS → Math (Runtime module namespace reference)
- Flock — IMPORTS → ResMgr (Runtime module namespace reference)
- Flock — IMPORTS → SoundGroups (Runtime module namespace reference)
- Flock — IMPORTS → math (Runtime module namespace reference)
- Flock — IMPORTS → math_utils (Runtime module namespace reference)
- Flock — IMPORTS → random (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:46Z | runtime_introspection | Read-only REPL inventory: 63 symbols and 66 relationships.
