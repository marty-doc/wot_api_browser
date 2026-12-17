# vehicle_extras runtime API

- Module: vehicle_extras
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:13Z
- Symbols: 87
- Resources: 0

## Runtime symbols

### vehicle_extras

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "AnimationSequence", 
    "BattleReplay", 
    "BigWorld", 
    "BlinkingLaserSight", 
    "CollisionFlags", 
    "DEFAULT_GUN_INSTALLATION_INDEX", 
    "DamageMarker", 
    "EffectsListPlayer", 
    "EntityExtra", 
    "IS_EDITOR", 
    "IS_UE_EDITOR", 
    "LOG_CODEPOINT_WARNING", 
    "LOG_CURRENT_EXCEPTION", 
    "LaserSightMatrixProvider", 
    "MAIN_TRACK_PAIR_IDX", 
    "Math", 
    "NoneExtra", 
    "R", 
    "ShowShooting", 
    "ShowShootingMultiGun", 
    "TankmanHealth", 
    "TrackHealth", 
    "TrackWithinTrackHealth", 
    "VehicleSlots", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "division", 
    "findSlot", 
    "i18n", 
    "logging", 
    "lrange", 
    "makeCallbackWeak", 
    "material_kinds", 
    "partial", 
    "print_function", 
    "processVehicleMultiShot", 
    "processVehicleSingleShot", 
    "reload", 
    "resolveGunPrefabEffects", 
    "shot_event", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "viewvalues", 
    "wheelHealths"
  ]
}

### vehicle_extras.BlinkingLaserSight

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_BlinkingLaserSight__onSequenceLoaded", 
    "_BlinkingLaserSight__stopAnimator", 
    "_BlinkingLaserSight__stopModel", 
    "_MAX_LASER_DISTANCE", 
    "_SEQUENCE_NAMES", 
    "_beamLength", 
    "_beamSeqs", 
    "_bindNode", 
    "_cleanup", 
    "_isEnabledBlinking", 
    "_newData", 
    "_readConfig", 
    "_shouldCollideTarget", 
    "_start", 
    "_update"
  ], 
  "bases": [
    "helpers.EntityExtra.EntityExtra"
  ]
}

### vehicle_extras.BlinkingLaserSight._BlinkingLaserSight__onSequenceLoaded

- Kind: method
- Signature: (seqName, data, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.BlinkingLaserSight", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "seqName", 
      "data", 
      "resourceRefs"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.BlinkingLaserSight._BlinkingLaserSight__stopAnimator

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.BlinkingLaserSight", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.BlinkingLaserSight._BlinkingLaserSight__stopModel

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.BlinkingLaserSight", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.BlinkingLaserSight._cleanup

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.BlinkingLaserSight", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.BlinkingLaserSight._newData

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.BlinkingLaserSight", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.BlinkingLaserSight._readConfig

- Kind: method
- Signature: (self, dataSection, containerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.BlinkingLaserSight", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dataSection", 
      "containerName"
    ], 
    "code_flags": 90115, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.BlinkingLaserSight._start

- Kind: method
- Signature: (self, data, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.BlinkingLaserSight", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "args"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.BlinkingLaserSight._update

- Kind: method
- Signature: (self, data, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.BlinkingLaserSight", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "args"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.CollisionFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "TRIANGLE_BLENDED", 
    "TRIANGLE_CAMERANOCOLLIDE", 
    "TRIANGLE_COLLISIONFLAG_MASK", 
    "TRIANGLE_DOUBLESIDED", 
    "TRIANGLE_MATERIALKIND_MASK", 
    "TRIANGLE_MATERIALKIND_SHIFT", 
    "TRIANGLE_NOCOLLIDE", 
    "TRIANGLE_NOT_IN_BSP", 
    "TRIANGLE_PROJECTILENOCOLLIDE", 
    "TRIANGLE_TERRAIN", 
    "TRIANGLE_TRANSPARENT", 
    "TRIANGLE_WATER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_extras.DEFAULT_GUN_INSTALLATION_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_extras.DamageMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDeviceUserString", 
    "_getSounds", 
    "_readConfig", 
    "deviceUserString", 
    "isTankman", 
    "sounds"
  ], 
  "bases": [
    "helpers.EntityExtra.EntityExtra"
  ]
}

### vehicle_extras.DamageMarker._getDeviceUserString

- Kind: method
- Signature: (self, dataSection, containerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.DamageMarker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dataSection", 
      "containerName"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.DamageMarker._getSounds

- Kind: method
- Signature: (self, soundSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.DamageMarker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundSection"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.DamageMarker._readConfig

- Kind: method
- Signature: (self, dataSection, containerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.DamageMarker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dataSection", 
      "containerName"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.DamageMarker.isTankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_extras.DamageMarker"
}

### vehicle_extras.EffectsListPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_EffectsListPlayer__getKeyPointIdx", 
    "_EffectsListPlayer__isNeedToPlay", 
    "_EffectsListPlayer__playKeyPoint", 
    "activeEffects", 
    "clear", 
    "clearInProgress", 
    "effectsList", 
    "isPlaying", 
    "keyOff", 
    "play", 
    "reattachTo", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_extras.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.EffectsListPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EffectsList.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.EffectsListPlayer._EffectsListPlayer__isNeedToPlay

- Kind: method
- Signature: (self, waitForKeyOff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.EffectsListPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "waitForKeyOff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EffectsList.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.EffectsListPlayer._EffectsListPlayer__playKeyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.EffectsListPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "waitForKeyOff"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/helpers/EffectsList.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.EffectsListPlayer.clear

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.EffectsListPlayer", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EffectsList.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.EffectsListPlayer.effectsList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_extras.EffectsListPlayer"
}

### vehicle_extras.EffectsListPlayer.isPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_extras.EffectsListPlayer"
}

### vehicle_extras.EffectsListPlayer.keyOff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.EffectsListPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "waitForNextKeyOff"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/helpers/EffectsList.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.EffectsListPlayer.play

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.EffectsListPlayer", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "model", 
      "startKeyPoint", 
      "callbackFunc", 
      "waitForKeyOff"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/helpers/EffectsList.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.EffectsListPlayer.reattachTo

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.EffectsListPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EffectsList.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.EffectsListPlayer.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.EffectsListPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "keepPosteffects", 
      "forceCallback", 
      "forceDelete"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/helpers/EffectsList.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.EntityExtra

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_cleanup", 
    "_newData", 
    "_raiseWrongConfig", 
    "_readConfig", 
    "_start", 
    "_update", 
    "index", 
    "isRunningFor", 
    "name", 
    "prerequisites", 
    "startFor", 
    "stop", 
    "stopFor", 
    "updateFor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_extras.EntityExtra._cleanup

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.EntityExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.EntityExtra._newData

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.EntityExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.EntityExtra._raiseWrongConfig

- Kind: method
- Signature: (self, paramName, containerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.EntityExtra", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "paramName", 
      "containerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.EntityExtra._readConfig

- Kind: method
- Signature: (self, dataSection, containerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.EntityExtra", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dataSection", 
      "containerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.EntityExtra._start

- Kind: method
- Signature: (self, data, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.EntityExtra", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.EntityExtra._update

- Kind: method
- Signature: (self, data, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.EntityExtra", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.EntityExtra.isRunningFor

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.EntityExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.EntityExtra.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.EntityExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.EntityExtra.startFor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.EntityExtra", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.EntityExtra.stop

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.EntityExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.EntityExtra.stopFor

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.EntityExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.EntityExtra.updateFor

- Kind: method
- Signature: (self, entity, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.EntityExtra", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### vehicle_extras.IS_UE_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### vehicle_extras.LOG_CODEPOINT_WARNING

- Kind: function
- Signature: (*kargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81991, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### vehicle_extras.LOG_CURRENT_EXCEPTION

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

### vehicle_extras.LaserSightMatrixProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_LaserSightMatrixProvider__beamLength", 
    "_LaserSightMatrixProvider__beamMatrix", 
    "beamLength", 
    "beamMatrix"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_extras.LaserSightMatrixProvider.beamLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_extras.LaserSightMatrixProvider"
}

### vehicle_extras.LaserSightMatrixProvider.beamMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_extras.LaserSightMatrixProvider"
}

### vehicle_extras.MAIN_TRACK_PAIR_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_extras.NoneExtra

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_start"
  ], 
  "bases": [
    "helpers.EntityExtra.EntityExtra"
  ]
}

### vehicle_extras.NoneExtra._start

- Kind: method
- Signature: (self, data, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.NoneExtra", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "args"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.ShowShooting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ShowShooting__doRecoil", 
    "_ShowShooting__doShot", 
    "_ShowShooting__onComplete", 
    "_ShowShooting__postVehicleShotEvent", 
    "_cleanup", 
    "_doGroundWaveEffect", 
    "_start"
  ], 
  "bases": [
    "helpers.EntityExtra.EntityExtra"
  ]
}

### vehicle_extras.ShowShooting._ShowShooting__doRecoil

- Kind: method
- Signature: (self, vehicle, gunModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.ShowShooting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "gunModel"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.ShowShooting._ShowShooting__doShot

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.ShowShooting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.ShowShooting._ShowShooting__onComplete

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.ShowShooting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.ShowShooting._ShowShooting__postVehicleShotEvent

- Kind: method
- Signature: (self, vehicle, shellType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.ShowShooting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "shellType"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.ShowShooting._cleanup

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.ShowShooting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.ShowShooting._doGroundWaveEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.ShowShooting", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicle", 
      "groundWaveEff", 
      "gunModel", 
      "gunNode"
    ], 
    "code_flags": 90179, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.ShowShooting._start

- Kind: method
- Signature: (self, data, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.ShowShooting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "args"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.ShowShootingMultiGun

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SHOT_ALL_GUNS", 
    "_ShowShootingMultiGun__doGunEffect", 
    "_ShowShootingMultiGun__doRecoil", 
    "_ShowShootingMultiGun__doShot", 
    "_cleanup", 
    "_start"
  ], 
  "bases": [
    "vehicle_extras.ShowShooting"
  ]
}

### vehicle_extras.ShowShootingMultiGun._ShowShootingMultiGun__doGunEffect

- Kind: method
- Signature: (self, data, gunIndexes, isLastEffect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.ShowShootingMultiGun", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "data", 
      "gunIndexes", 
      "isLastEffect"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.ShowShootingMultiGun._ShowShootingMultiGun__doRecoil

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.ShowShootingMultiGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.ShowShootingMultiGun._ShowShootingMultiGun__doShot

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.ShowShootingMultiGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.ShowShootingMultiGun._cleanup

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.ShowShootingMultiGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.ShowShootingMultiGun._start

- Kind: method
- Signature: (self, data, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.ShowShootingMultiGun", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "args"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.TankmanHealth

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isTankman"
  ], 
  "bases": [
    "vehicle_extras.DamageMarker"
  ]
}

### vehicle_extras.TankmanHealth.isTankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_extras.TankmanHealth"
}

### vehicle_extras.TrackHealth

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_TrackHealth__isLeft", 
    "_cleanup", 
    "_getDeviceUserString", 
    "_readConfig", 
    "_start", 
    "_trackPairIndex"
  ], 
  "bases": [
    "vehicle_extras.DamageMarker"
  ]
}

### vehicle_extras.TrackHealth._cleanup

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.TrackHealth", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.TrackHealth._getDeviceUserString

- Kind: method
- Signature: (self, dataSection, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.TrackHealth", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dataSection", 
      "_"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.TrackHealth._readConfig

- Kind: method
- Signature: (self, dataSection, containerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.TrackHealth", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dataSection", 
      "containerName"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.TrackHealth._start

- Kind: method
- Signature: (self, data, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.TrackHealth", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "args"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.TrackWithinTrackHealth

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getDeviceUserString"
  ], 
  "bases": [
    "vehicle_extras.TrackHealth"
  ]
}

### vehicle_extras.TrackWithinTrackHealth._getDeviceUserString

- Kind: method
- Signature: (self, dataSection, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras.TrackWithinTrackHealth", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dataSection", 
      "_"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.VehicleSlots

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CHASSIS", 
    "GUN", 
    "GUN_COLLISION", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL", 
    "TURRET", 
    "TURRET_COLLISION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### vehicle_extras._logger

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

### vehicle_extras.findSlot

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

findSlot(arg0: cgf::GameObject, arg1: unicode) -> cgf::GameObject


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "findSlot(arg0: cgf::GameObject, arg1: unicode) -> cgf::GameObject\n", 
    "kind": "native_callable"
  }
}

### vehicle_extras.lrange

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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "range(stop) -> list of integers\nrange(start, stop[, step]) -> list of integers\n\nReturn a list containing an arithmetic progression of integers.\nrange(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.\nWhen step is given, it specifies the increment (or decrement).\nFor example, range(4) returns [0, 1, 2, 3].  The end point is omitted!\nThese are exactly the valid indices for a list of 4 elements.", 
    "kind": "native_callable"
  }
}

### vehicle_extras.makeCallbackWeak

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

### vehicle_extras.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_extras.processVehicleMultiShot

- Kind: function
- Signature: (vehicle, gunInstallationSlot, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicle", 
      "gunInstallationSlot", 
      "gunIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/shooting_helpers.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.processVehicleSingleShot

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicle", 
      "gunInstallationSlot", 
      "gunIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/vehicle_systems/shooting_helpers.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.reload

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.resolveGunPrefabEffects

- Kind: function
- Signature: (gunPrefabEffects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gunPrefabEffects"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/prefab_effects.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### vehicle_extras.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### vehicle_extras.wheelHealths

- Kind: function
- Signature: (name, index, containerName, dataSection, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "name", 
      "index", 
      "containerName", 
      "dataSection", 
      "vehType"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_extras.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicle_extras.BlinkingLaserSight — DECLARES_METHOD → vehicle_extras.BlinkingLaserSight._BlinkingLaserSight__onSequenceLoaded (Runtime class dictionary)
- vehicle_extras.BlinkingLaserSight — DECLARES_METHOD → vehicle_extras.BlinkingLaserSight._BlinkingLaserSight__stopAnimator (Runtime class dictionary)
- vehicle_extras.BlinkingLaserSight — DECLARES_METHOD → vehicle_extras.BlinkingLaserSight._BlinkingLaserSight__stopModel (Runtime class dictionary)
- vehicle_extras.BlinkingLaserSight — DECLARES_METHOD → vehicle_extras.BlinkingLaserSight._cleanup (Runtime class dictionary)
- vehicle_extras.BlinkingLaserSight — DECLARES_METHOD → vehicle_extras.BlinkingLaserSight._newData (Runtime class dictionary)
- vehicle_extras.BlinkingLaserSight — DECLARES_METHOD → vehicle_extras.BlinkingLaserSight._readConfig (Runtime class dictionary)
- vehicle_extras.BlinkingLaserSight — DECLARES_METHOD → vehicle_extras.BlinkingLaserSight._start (Runtime class dictionary)
- vehicle_extras.BlinkingLaserSight — DECLARES_METHOD → vehicle_extras.BlinkingLaserSight._update (Runtime class dictionary)
- vehicle_extras.BlinkingLaserSight — INHERITS → helpers.EntityExtra.EntityExtra (Runtime class __bases__)
- vehicle_extras.CollisionFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_extras.DamageMarker — DECLARES_METHOD → vehicle_extras.DamageMarker._getDeviceUserString (Runtime class dictionary)
- vehicle_extras.DamageMarker — DECLARES_METHOD → vehicle_extras.DamageMarker._getSounds (Runtime class dictionary)
- vehicle_extras.DamageMarker — DECLARES_METHOD → vehicle_extras.DamageMarker._readConfig (Runtime class dictionary)
- vehicle_extras.DamageMarker — DECLARES_PROPERTY → vehicle_extras.DamageMarker.isTankman (Runtime property descriptor)
- vehicle_extras.DamageMarker — INHERITS → helpers.EntityExtra.EntityExtra (Runtime class __bases__)
- vehicle_extras.EffectsListPlayer — DECLARES_METHOD → vehicle_extras.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx (Runtime class dictionary)
- vehicle_extras.EffectsListPlayer — DECLARES_METHOD → vehicle_extras.EffectsListPlayer._EffectsListPlayer__isNeedToPlay (Runtime class dictionary)
- vehicle_extras.EffectsListPlayer — DECLARES_METHOD → vehicle_extras.EffectsListPlayer._EffectsListPlayer__playKeyPoint (Runtime class dictionary)
- vehicle_extras.EffectsListPlayer — DECLARES_METHOD → vehicle_extras.EffectsListPlayer.clear (Runtime class dictionary)
- vehicle_extras.EffectsListPlayer — DECLARES_METHOD → vehicle_extras.EffectsListPlayer.keyOff (Runtime class dictionary)
- vehicle_extras.EffectsListPlayer — DECLARES_METHOD → vehicle_extras.EffectsListPlayer.play (Runtime class dictionary)
- vehicle_extras.EffectsListPlayer — DECLARES_METHOD → vehicle_extras.EffectsListPlayer.reattachTo (Runtime class dictionary)
- vehicle_extras.EffectsListPlayer — DECLARES_METHOD → vehicle_extras.EffectsListPlayer.stop (Runtime class dictionary)
- vehicle_extras.EffectsListPlayer — DECLARES_PROPERTY → vehicle_extras.EffectsListPlayer.effectsList (Runtime property descriptor)
- vehicle_extras.EffectsListPlayer — DECLARES_PROPERTY → vehicle_extras.EffectsListPlayer.isPlaying (Runtime property descriptor)
- vehicle_extras.EffectsListPlayer — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_extras.EntityExtra — DECLARES_METHOD → vehicle_extras.EntityExtra._cleanup (Runtime class dictionary)
- vehicle_extras.EntityExtra — DECLARES_METHOD → vehicle_extras.EntityExtra._newData (Runtime class dictionary)
- vehicle_extras.EntityExtra — DECLARES_METHOD → vehicle_extras.EntityExtra._raiseWrongConfig (Runtime class dictionary)
- vehicle_extras.EntityExtra — DECLARES_METHOD → vehicle_extras.EntityExtra._readConfig (Runtime class dictionary)
- vehicle_extras.EntityExtra — DECLARES_METHOD → vehicle_extras.EntityExtra._start (Runtime class dictionary)
- vehicle_extras.EntityExtra — DECLARES_METHOD → vehicle_extras.EntityExtra._update (Runtime class dictionary)
- vehicle_extras.EntityExtra — DECLARES_METHOD → vehicle_extras.EntityExtra.isRunningFor (Runtime class dictionary)
- vehicle_extras.EntityExtra — DECLARES_METHOD → vehicle_extras.EntityExtra.prerequisites (Runtime class dictionary)
- vehicle_extras.EntityExtra — DECLARES_METHOD → vehicle_extras.EntityExtra.startFor (Runtime class dictionary)
- vehicle_extras.EntityExtra — DECLARES_METHOD → vehicle_extras.EntityExtra.stop (Runtime class dictionary)
- vehicle_extras.EntityExtra — DECLARES_METHOD → vehicle_extras.EntityExtra.stopFor (Runtime class dictionary)
- vehicle_extras.EntityExtra — DECLARES_METHOD → vehicle_extras.EntityExtra.updateFor (Runtime class dictionary)
- vehicle_extras.EntityExtra — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_extras.LaserSightMatrixProvider — DECLARES_PROPERTY → vehicle_extras.LaserSightMatrixProvider.beamLength (Runtime property descriptor)
- vehicle_extras.LaserSightMatrixProvider — DECLARES_PROPERTY → vehicle_extras.LaserSightMatrixProvider.beamMatrix (Runtime property descriptor)
- vehicle_extras.LaserSightMatrixProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_extras.NoneExtra — DECLARES_METHOD → vehicle_extras.NoneExtra._start (Runtime class dictionary)
- vehicle_extras.NoneExtra — INHERITS → helpers.EntityExtra.EntityExtra (Runtime class __bases__)
- vehicle_extras.ShowShootingMultiGun — DECLARES_METHOD → vehicle_extras.ShowShootingMultiGun._ShowShootingMultiGun__doGunEffect (Runtime class dictionary)
- vehicle_extras.ShowShootingMultiGun — DECLARES_METHOD → vehicle_extras.ShowShootingMultiGun._ShowShootingMultiGun__doRecoil (Runtime class dictionary)
- vehicle_extras.ShowShootingMultiGun — DECLARES_METHOD → vehicle_extras.ShowShootingMultiGun._ShowShootingMultiGun__doShot (Runtime class dictionary)
- vehicle_extras.ShowShootingMultiGun — DECLARES_METHOD → vehicle_extras.ShowShootingMultiGun._cleanup (Runtime class dictionary)
- vehicle_extras.ShowShootingMultiGun — DECLARES_METHOD → vehicle_extras.ShowShootingMultiGun._start (Runtime class dictionary)
- vehicle_extras.ShowShootingMultiGun — INHERITS → vehicle_extras.ShowShooting (Runtime class __bases__)
- vehicle_extras.ShowShooting — DECLARES_METHOD → vehicle_extras.ShowShooting._ShowShooting__doRecoil (Runtime class dictionary)
- vehicle_extras.ShowShooting — DECLARES_METHOD → vehicle_extras.ShowShooting._ShowShooting__doShot (Runtime class dictionary)
- vehicle_extras.ShowShooting — DECLARES_METHOD → vehicle_extras.ShowShooting._ShowShooting__onComplete (Runtime class dictionary)
- vehicle_extras.ShowShooting — DECLARES_METHOD → vehicle_extras.ShowShooting._ShowShooting__postVehicleShotEvent (Runtime class dictionary)
- vehicle_extras.ShowShooting — DECLARES_METHOD → vehicle_extras.ShowShooting._cleanup (Runtime class dictionary)
- vehicle_extras.ShowShooting — DECLARES_METHOD → vehicle_extras.ShowShooting._doGroundWaveEffect (Runtime class dictionary)
- vehicle_extras.ShowShooting — DECLARES_METHOD → vehicle_extras.ShowShooting._start (Runtime class dictionary)
- vehicle_extras.ShowShooting — INHERITS → helpers.EntityExtra.EntityExtra (Runtime class __bases__)
- vehicle_extras.TankmanHealth — DECLARES_PROPERTY → vehicle_extras.TankmanHealth.isTankman (Runtime property descriptor)
- vehicle_extras.TankmanHealth — INHERITS → vehicle_extras.DamageMarker (Runtime class __bases__)
- vehicle_extras.TrackHealth — DECLARES_METHOD → vehicle_extras.TrackHealth._cleanup (Runtime class dictionary)
- vehicle_extras.TrackHealth — DECLARES_METHOD → vehicle_extras.TrackHealth._getDeviceUserString (Runtime class dictionary)
- vehicle_extras.TrackHealth — DECLARES_METHOD → vehicle_extras.TrackHealth._readConfig (Runtime class dictionary)
- vehicle_extras.TrackHealth — DECLARES_METHOD → vehicle_extras.TrackHealth._start (Runtime class dictionary)
- vehicle_extras.TrackHealth — INHERITS → vehicle_extras.DamageMarker (Runtime class __bases__)
- vehicle_extras.TrackWithinTrackHealth — DECLARES_METHOD → vehicle_extras.TrackWithinTrackHealth._getDeviceUserString (Runtime class dictionary)
- vehicle_extras.TrackWithinTrackHealth — INHERITS → vehicle_extras.TrackHealth (Runtime class __bases__)
- vehicle_extras.VehicleSlots — INHERITS → enum.Enum (Runtime class __bases__)
- vehicle_extras.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_extras — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_extras — IMPORTS → AnimationSequence (Runtime module namespace reference)
- vehicle_extras — IMPORTS → BattleReplay (Runtime module namespace reference)
- vehicle_extras — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicle_extras — IMPORTS → Math (Runtime module namespace reference)
- vehicle_extras — IMPORTS → cgf_events.shot_event (Runtime module namespace reference)
- vehicle_extras — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- vehicle_extras — IMPORTS → helpers.i18n (Runtime module namespace reference)
- vehicle_extras — IMPORTS → items.vehicles (Runtime module namespace reference)
- vehicle_extras — IMPORTS → logging (Runtime module namespace reference)
- vehicle_extras — IMPORTS → material_kinds (Runtime module namespace reference)
- vehicle_extras — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:13Z | runtime_introspection | Read-only REPL inventory: 87 symbols and 81 relationships.
