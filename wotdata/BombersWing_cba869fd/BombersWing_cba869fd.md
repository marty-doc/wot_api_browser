# BombersWing runtime API

- Module: BombersWing
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:58Z
- Symbols: 97
- Resources: 0

## Runtime symbols

### BombersWing

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "AREA_LENGTH_SCALE_FACTOR", 
    "AnimationSequence", 
    "BigWorld", 
    "Bomber", 
    "BomberDesc", 
    "BombersWing", 
    "CallbackDelayer", 
    "CompoundBomber", 
    "CurveControlPoint", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "SoundGroups", 
    "Vector3", 
    "_GRAVITY", 
    "_INITIAL_RETREAT_SHIFT", 
    "_MINIMAL_RETREAT_HEIGHT", 
    "_MINIMAL_RETREAT_VELOCITY_FACTOR", 
    "_RETREAT_SUBDIVISION_FACTOR", 
    "absolute_import", 
    "division", 
    "helpers", 
    "lmap", 
    "lzip", 
    "makeCallbackWeak", 
    "math", 
    "namedtuple", 
    "vehicles"
  ]
}

### BombersWing.AREA_LENGTH_SCALE_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### BombersWing.Bomber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ROLL_SPEED", 
    "_Bomber__onFlightStarted", 
    "_loadRes", 
    "_onAttackEnded", 
    "_onModelLoaded", 
    "_playSound", 
    "addControlPoint", 
    "destroy", 
    "model", 
    "motor", 
    "setVisible", 
    "startAttack", 
    "timeOffset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BombersWing.Bomber._Bomber__onFlightStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.Bomber", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.Bomber._loadRes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.Bomber", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.Bomber._onAttackEnded

- Kind: method
- Signature: (self, position, velocity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.Bomber", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "position", 
      "velocity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.Bomber._onModelLoaded

- Kind: method
- Signature: (self, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.Bomber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceRefs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.Bomber._playSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.Bomber", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.Bomber.addControlPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.Bomber", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "position", 
      "velocity", 
      "time", 
      "attackEnded"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.Bomber.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.Bomber", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.Bomber.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.Bomber"
}

### BombersWing.Bomber.motor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.Bomber"
}

### BombersWing.Bomber.setVisible

- Kind: method
- Signature: (self, newVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.Bomber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.Bomber.startAttack

- Kind: method
- Signature: (self, isAttacking)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.Bomber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isAttacking"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.Bomber.timeOffset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.Bomber"
}

### BombersWing.BomberDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BomberDesc(modelName, soundEvent, initPointA, initPointB, flyAnimation)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "flyAnimation", 
    "initPointA", 
    "initPointB", 
    "modelName", 
    "soundEvent"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### BombersWing.BomberDesc._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.BomberDesc", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.BomberDesc._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BomberDesc object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "BombersWing.BomberDesc", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.BomberDesc._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BomberDesc object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "BombersWing.BomberDesc", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### BombersWing.BomberDesc.flyAnimation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.BomberDesc"
}

### BombersWing.BomberDesc.initPointA

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.BomberDesc"
}

### BombersWing.BomberDesc.initPointB

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.BomberDesc"
}

### BombersWing.BomberDesc.modelName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.BomberDesc"
}

### BombersWing.BomberDesc.soundEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.BomberDesc"
}

### BombersWing.BombersWing

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BombersWing__calculateDirAndNorm", 
    "_BombersWing__calculateOffset", 
    "_BombersWing__calculateSpeed", 
    "_BombersWing__convertTime", 
    "_BombersWing__generateRetreatPoints", 
    "_BombersWing__generateRetreatTrajectory", 
    "_BombersWing__onFlightComplete", 
    "_BombersWing__readData", 
    "addControlPoint", 
    "destroy", 
    "setVisible", 
    "withdrawn"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### BombersWing.BombersWing._BombersWing__calculateDirAndNorm

- Kind: method
- Signature: (self, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.BombersWing", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "direction"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.BombersWing._BombersWing__calculateOffset

- Kind: method
- Signature: (self, offset, flatDirAndNorm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.BombersWing", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "offset", 
      "flatDirAndNorm"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.BombersWing._BombersWing__calculateSpeed

- Kind: method
- Signature: (self, start, finish)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.BombersWing", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "start", 
      "finish"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.BombersWing._BombersWing__convertTime

- Kind: method
- Signature: (self, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.BombersWing", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "time"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.BombersWing._BombersWing__generateRetreatPoints

- Kind: method
- Signature: (self, bombingEndPosition, bombingEndTime, positions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.BombersWing", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "bombingEndPosition", 
      "bombingEndTime", 
      "positions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.BombersWing._BombersWing__generateRetreatTrajectory

- Kind: method
- Signature: (self, idealFlightHeight, bombingEndPosition, bombingDir, bombingEndTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.BombersWing", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "idealFlightHeight", 
      "bombingEndPosition", 
      "bombingDir", 
      "bombingEndTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.BombersWing._BombersWing__onFlightComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.BombersWing", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.BombersWing._BombersWing__readData

- Kind: method
- Signature: (self, equipmentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.BombersWing", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "equipmentID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.BombersWing.addControlPoint

- Kind: method
- Signature: (self, curveControlPoints, bombing)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.BombersWing", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "curveControlPoints", 
      "bombing"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.BombersWing.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.BombersWing", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.BombersWing.setVisible

- Kind: method
- Signature: (self, newVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.BombersWing", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.BombersWing.withdrawn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.BombersWing"
}

### BombersWing.CallbackDelayer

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

### BombersWing.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.CallbackDelayer", 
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

### BombersWing.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.CallbackDelayer", 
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

### BombersWing.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.CallbackDelayer", 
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

### BombersWing.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.CallbackDelayer", 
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

### BombersWing.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.CallbackDelayer", 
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

### BombersWing.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.CallbackDelayer", 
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

### BombersWing.CompoundBomber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_CompoundBomber__onFlightStarted", 
    "_loadRes", 
    "_onAttackEnded", 
    "_onModelLoaded", 
    "destroy", 
    "setTrigger", 
    "tick"
  ], 
  "bases": [
    "BombersWing.Bomber"
  ]
}

### BombersWing.CompoundBomber._CompoundBomber__onFlightStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.CompoundBomber", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.CompoundBomber._loadRes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.CompoundBomber", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.CompoundBomber._onAttackEnded

- Kind: method
- Signature: (self, position, velocity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.CompoundBomber", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "position", 
      "velocity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.CompoundBomber._onModelLoaded

- Kind: method
- Signature: (self, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.CompoundBomber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceRefs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.CompoundBomber.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.CompoundBomber", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.CompoundBomber.setTrigger

- Kind: method
- Signature: (self, triggerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.CompoundBomber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "triggerName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.CompoundBomber.tick

- Kind: method
- Signature: (self, currentTime, timeDelta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.CompoundBomber", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentTime", 
      "timeDelta"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BombersWing.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.CurveControlPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CurveControlPoint(position, direction, time)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "direction", 
    "position", 
    "time"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### BombersWing.CurveControlPoint._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BombersWing.CurveControlPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.CurveControlPoint._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CurveControlPoint object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "BombersWing.CurveControlPoint", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BombersWing.CurveControlPoint._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CurveControlPoint object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "BombersWing.CurveControlPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### BombersWing.CurveControlPoint.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.CurveControlPoint"
}

### BombersWing.CurveControlPoint.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.CurveControlPoint"
}

### BombersWing.CurveControlPoint.time

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.CurveControlPoint"
}

### BombersWing.LOG_CURRENT_EXCEPTION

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

### BombersWing.LOG_ERROR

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

### BombersWing.Vector3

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

### BombersWing.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "BombersWing.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### BombersWing.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "BombersWing.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### BombersWing.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "BombersWing.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### BombersWing.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "BombersWing.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### BombersWing.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "BombersWing.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### BombersWing.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "BombersWing.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### BombersWing.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "BombersWing.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### BombersWing.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "BombersWing.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### BombersWing.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "BombersWing.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### BombersWing.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "BombersWing.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### BombersWing.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "BombersWing.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### BombersWing.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "BombersWing.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### BombersWing.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "BombersWing.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### BombersWing.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "BombersWing.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### BombersWing.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "BombersWing.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### BombersWing.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "BombersWing.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### BombersWing.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "BombersWing.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### BombersWing.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "BombersWing.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### BombersWing.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "BombersWing.Vector3"
}

### BombersWing._GRAVITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### BombersWing._INITIAL_RETREAT_SHIFT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### BombersWing._MINIMAL_RETREAT_HEIGHT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### BombersWing._MINIMAL_RETREAT_VELOCITY_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### BombersWing._RETREAT_SUBDIVISION_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### BombersWing.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "map(function, sequence[, sequence, ...]) -> list\n\nReturn a list of the results of applying the function to the items of\nthe argument sequence(s).  If more than one sequence is given, the\nfunction is called with an argument list consisting of the corresponding\nitem of each sequence, substituting None for missing values when not all\nsequences have the same length.  If the function is None, return a list of\nthe items of the sequence (or a list of tuples if more than one sequence).", 
    "kind": "native_callable"
  }
}

### BombersWing.lzip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]

Return a list of tuples, where each tuple contains the i-th element
from each of the argument sequences.  The returned list is truncated
in length to the length of the shortest argument sequence.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]\n\nReturn a list of tuples, where each tuple contains the i-th element\nfrom each of the argument sequences.  The returned list is truncated\nin length to the length of the shortest argument sequence.", 
    "kind": "native_callable"
  }
}

### BombersWing.makeCallbackWeak

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callback"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/stricted_loading.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### BombersWing.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- BombersWing.BomberDesc — DECLARES_METHOD → BombersWing.BomberDesc._asdict (Runtime class dictionary)
- BombersWing.BomberDesc — DECLARES_METHOD → BombersWing.BomberDesc._make (Runtime class dictionary)
- BombersWing.BomberDesc — DECLARES_METHOD → BombersWing.BomberDesc._replace (Runtime class dictionary)
- BombersWing.BomberDesc — DECLARES_PROPERTY → BombersWing.BomberDesc.flyAnimation (Runtime property descriptor)
- BombersWing.BomberDesc — DECLARES_PROPERTY → BombersWing.BomberDesc.initPointA (Runtime property descriptor)
- BombersWing.BomberDesc — DECLARES_PROPERTY → BombersWing.BomberDesc.initPointB (Runtime property descriptor)
- BombersWing.BomberDesc — DECLARES_PROPERTY → BombersWing.BomberDesc.modelName (Runtime property descriptor)
- BombersWing.BomberDesc — DECLARES_PROPERTY → BombersWing.BomberDesc.soundEvent (Runtime property descriptor)
- BombersWing.BomberDesc — INHERITS → __builtin__.tuple (Runtime class __bases__)
- BombersWing.BombersWing — DECLARES_METHOD → BombersWing.BombersWing._BombersWing__calculateDirAndNorm (Runtime class dictionary)
- BombersWing.BombersWing — DECLARES_METHOD → BombersWing.BombersWing._BombersWing__calculateOffset (Runtime class dictionary)
- BombersWing.BombersWing — DECLARES_METHOD → BombersWing.BombersWing._BombersWing__calculateSpeed (Runtime class dictionary)
- BombersWing.BombersWing — DECLARES_METHOD → BombersWing.BombersWing._BombersWing__convertTime (Runtime class dictionary)
- BombersWing.BombersWing — DECLARES_METHOD → BombersWing.BombersWing._BombersWing__generateRetreatPoints (Runtime class dictionary)
- BombersWing.BombersWing — DECLARES_METHOD → BombersWing.BombersWing._BombersWing__generateRetreatTrajectory (Runtime class dictionary)
- BombersWing.BombersWing — DECLARES_METHOD → BombersWing.BombersWing._BombersWing__onFlightComplete (Runtime class dictionary)
- BombersWing.BombersWing — DECLARES_METHOD → BombersWing.BombersWing._BombersWing__readData (Runtime class dictionary)
- BombersWing.BombersWing — DECLARES_METHOD → BombersWing.BombersWing.addControlPoint (Runtime class dictionary)
- BombersWing.BombersWing — DECLARES_METHOD → BombersWing.BombersWing.destroy (Runtime class dictionary)
- BombersWing.BombersWing — DECLARES_METHOD → BombersWing.BombersWing.setVisible (Runtime class dictionary)
- BombersWing.BombersWing — DECLARES_PROPERTY → BombersWing.BombersWing.withdrawn (Runtime property descriptor)
- BombersWing.BombersWing — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- BombersWing.Bomber — DECLARES_METHOD → BombersWing.Bomber._Bomber__onFlightStarted (Runtime class dictionary)
- BombersWing.Bomber — DECLARES_METHOD → BombersWing.Bomber._loadRes (Runtime class dictionary)
- BombersWing.Bomber — DECLARES_METHOD → BombersWing.Bomber._onAttackEnded (Runtime class dictionary)
- BombersWing.Bomber — DECLARES_METHOD → BombersWing.Bomber._onModelLoaded (Runtime class dictionary)
- BombersWing.Bomber — DECLARES_METHOD → BombersWing.Bomber._playSound (Runtime class dictionary)
- BombersWing.Bomber — DECLARES_METHOD → BombersWing.Bomber.addControlPoint (Runtime class dictionary)
- BombersWing.Bomber — DECLARES_METHOD → BombersWing.Bomber.destroy (Runtime class dictionary)
- BombersWing.Bomber — DECLARES_METHOD → BombersWing.Bomber.setVisible (Runtime class dictionary)
- BombersWing.Bomber — DECLARES_METHOD → BombersWing.Bomber.startAttack (Runtime class dictionary)
- BombersWing.Bomber — DECLARES_PROPERTY → BombersWing.Bomber.model (Runtime property descriptor)
- BombersWing.Bomber — DECLARES_PROPERTY → BombersWing.Bomber.motor (Runtime property descriptor)
- BombersWing.Bomber — DECLARES_PROPERTY → BombersWing.Bomber.timeOffset (Runtime property descriptor)
- BombersWing.Bomber — INHERITS → __builtin__.object (Runtime class __bases__)
- BombersWing.CallbackDelayer — DECLARES_METHOD → BombersWing.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- BombersWing.CallbackDelayer — DECLARES_METHOD → BombersWing.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- BombersWing.CallbackDelayer — DECLARES_METHOD → BombersWing.CallbackDelayer.delayCallback (Runtime class dictionary)
- BombersWing.CallbackDelayer — DECLARES_METHOD → BombersWing.CallbackDelayer.destroy (Runtime class dictionary)
- BombersWing.CallbackDelayer — DECLARES_METHOD → BombersWing.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- BombersWing.CallbackDelayer — DECLARES_METHOD → BombersWing.CallbackDelayer.stopCallback (Runtime class dictionary)
- BombersWing.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- BombersWing.CompoundBomber — DECLARES_METHOD → BombersWing.CompoundBomber._CompoundBomber__onFlightStarted (Runtime class dictionary)
- BombersWing.CompoundBomber — DECLARES_METHOD → BombersWing.CompoundBomber._loadRes (Runtime class dictionary)
- BombersWing.CompoundBomber — DECLARES_METHOD → BombersWing.CompoundBomber._onAttackEnded (Runtime class dictionary)
- BombersWing.CompoundBomber — DECLARES_METHOD → BombersWing.CompoundBomber._onModelLoaded (Runtime class dictionary)
- BombersWing.CompoundBomber — DECLARES_METHOD → BombersWing.CompoundBomber.destroy (Runtime class dictionary)
- BombersWing.CompoundBomber — DECLARES_METHOD → BombersWing.CompoundBomber.setTrigger (Runtime class dictionary)
- BombersWing.CompoundBomber — DECLARES_METHOD → BombersWing.CompoundBomber.tick (Runtime class dictionary)
- BombersWing.CompoundBomber — INHERITS → BombersWing.Bomber (Runtime class __bases__)
- BombersWing.CurveControlPoint — DECLARES_METHOD → BombersWing.CurveControlPoint._asdict (Runtime class dictionary)
- BombersWing.CurveControlPoint — DECLARES_METHOD → BombersWing.CurveControlPoint._make (Runtime class dictionary)
- BombersWing.CurveControlPoint — DECLARES_METHOD → BombersWing.CurveControlPoint._replace (Runtime class dictionary)
- BombersWing.CurveControlPoint — DECLARES_PROPERTY → BombersWing.CurveControlPoint.direction (Runtime property descriptor)
- BombersWing.CurveControlPoint — DECLARES_PROPERTY → BombersWing.CurveControlPoint.position (Runtime property descriptor)
- BombersWing.CurveControlPoint — DECLARES_PROPERTY → BombersWing.CurveControlPoint.time (Runtime property descriptor)
- BombersWing.CurveControlPoint — INHERITS → __builtin__.tuple (Runtime class __bases__)
- BombersWing.Vector3 — DECLARES_METHOD → BombersWing.Vector3.angle (Runtime class dictionary)
- BombersWing.Vector3 — DECLARES_METHOD → BombersWing.Vector3.cross2D (Runtime class dictionary)
- BombersWing.Vector3 — DECLARES_METHOD → BombersWing.Vector3.distSqrTo (Runtime class dictionary)
- BombersWing.Vector3 — DECLARES_METHOD → BombersWing.Vector3.distTo (Runtime class dictionary)
- BombersWing.Vector3 — DECLARES_METHOD → BombersWing.Vector3.dot (Runtime class dictionary)
- BombersWing.Vector3 — DECLARES_METHOD → BombersWing.Vector3.flatDistSqrTo (Runtime class dictionary)
- BombersWing.Vector3 — DECLARES_METHOD → BombersWing.Vector3.flatDistTo (Runtime class dictionary)
- BombersWing.Vector3 — DECLARES_METHOD → BombersWing.Vector3.getVector (Runtime class dictionary)
- BombersWing.Vector3 — DECLARES_METHOD → BombersWing.Vector3.isFinite (Runtime class dictionary)
- BombersWing.Vector3 — DECLARES_METHOD → BombersWing.Vector3.isZero (Runtime class dictionary)
- BombersWing.Vector3 — DECLARES_METHOD → BombersWing.Vector3.list (Runtime class dictionary)
- BombersWing.Vector3 — DECLARES_METHOD → BombersWing.Vector3.normalise (Runtime class dictionary)
- BombersWing.Vector3 — DECLARES_METHOD → BombersWing.Vector3.scale (Runtime class dictionary)
- BombersWing.Vector3 — DECLARES_METHOD → BombersWing.Vector3.set (Runtime class dictionary)
- BombersWing.Vector3 — DECLARES_METHOD → BombersWing.Vector3.setPitchYaw (Runtime class dictionary)
- BombersWing.Vector3 — DECLARES_METHOD → BombersWing.Vector3.setVector (Runtime class dictionary)
- BombersWing.Vector3 — DECLARES_METHOD → BombersWing.Vector3.signedAngle (Runtime class dictionary)
- BombersWing.Vector3 — DECLARES_METHOD → BombersWing.Vector3.tuple (Runtime class dictionary)
- BombersWing.Vector3 — DECLARES_PROPERTY → BombersWing.Vector3.isReference (Runtime property descriptor)
- BombersWing.Vector3 — DECLARES_PROPERTY → BombersWing.Vector3.length (Runtime property descriptor)
- BombersWing.Vector3 — DECLARES_PROPERTY → BombersWing.Vector3.lengthSquared (Runtime property descriptor)
- BombersWing.Vector3 — DECLARES_PROPERTY → BombersWing.Vector3.pitch (Runtime property descriptor)
- BombersWing.Vector3 — DECLARES_PROPERTY → BombersWing.Vector3.x (Runtime property descriptor)
- BombersWing.Vector3 — DECLARES_PROPERTY → BombersWing.Vector3.y (Runtime property descriptor)
- BombersWing.Vector3 — DECLARES_PROPERTY → BombersWing.Vector3.yaw (Runtime property descriptor)
- BombersWing.Vector3 — DECLARES_PROPERTY → BombersWing.Vector3.z (Runtime property descriptor)
- BombersWing.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- BombersWing — IMPORTS → AnimationSequence (Runtime module namespace reference)
- BombersWing — IMPORTS → BigWorld (Runtime module namespace reference)
- BombersWing — IMPORTS → SoundGroups (Runtime module namespace reference)
- BombersWing — IMPORTS → helpers (Runtime module namespace reference)
- BombersWing — IMPORTS → items.vehicles (Runtime module namespace reference)
- BombersWing — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:58Z | runtime_introspection | Read-only REPL inventory: 97 symbols and 90 relationships.
