# vehicle_systems.components.CrashedTracks runtime API

- Module: vehicle_systems.components.CrashedTracks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:17Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### vehicle_systems.components.CrashedTracks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "CHASSIS_ITEM_TYPE", 
    "CrashedTracksController", 
    "CrashedTracksSystem", 
    "DEFAULT_TRACK_HIT_VECTOR", 
    "IS_EDITOR", 
    "MAIN_TRACK_PAIR_IDX", 
    "Math", 
    "ModelsSetParams", 
    "TankPartNames", 
    "TrackState", 
    "Vehicular", 
    "_TRACK_SIDE", 
    "absolute_import", 
    "getPartModelsFromDesc", 
    "loadingPriority", 
    "lrange", 
    "makeCallbackWeak", 
    "math_utils", 
    "model_assembler", 
    "registerComponent", 
    "weakref"
  ]
}

### vehicle_systems.components.CrashedTracks.CHASSIS_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "MONOLITHIC", 
    "SEPARATE", 
    "TRACK_WITHIN_TRACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_CrashedTracksController__applyVisibilityMask", 
    "_CrashedTracksController__getEmptyTrackStates", 
    "_CrashedTracksController__hasCrashedTracks", 
    "_CrashedTracksController__isBrokenButDebris", 
    "_CrashedTracksController__loadModel", 
    "_CrashedTracksController__onModelLoaded", 
    "_CrashedTracksController__reset", 
    "_CrashedTracksController__resetBrokenTracks", 
    "_CrashedTracksController__setCrashedTrack", 
    "_CrashedTracksController__setupTrackAssembler", 
    "_CrashedTracksController__setupTracksHiding", 
    "activate", 
    "addCrashedTrack", 
    "deactivate", 
    "delCrashedTrack", 
    "destroy", 
    "domain", 
    "getPairsCnt", 
    "getTrackStates", 
    "hasDebris", 
    "isLeftTrackBroken", 
    "isRightTrackBroken", 
    "receiveShotImpulse", 
    "setVehicle", 
    "setVisible", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__applyVisibilityMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__getEmptyTrackStates

- Kind: method
- Signature: (self, pairsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pairsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__hasCrashedTracks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__isBrokenButDebris

- Kind: method
- Signature: (self, side, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "side", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__loadModel

- Kind: method
- Signature: (self, trackAssembler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "trackAssembler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__onModelLoaded

- Kind: method
- Signature: (self, resources)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resources"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__resetBrokenTracks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__setCrashedTrack

- Kind: method
- Signature: (self, isLeft, pairIndex, isBroken, hitPoint, isDebris)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isLeft", 
      "pairIndex", 
      "isBroken", 
      "hitPoint", 
      "isDebris"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__setupTrackAssembler

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__setupTracksHiding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController.addCrashedTrack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isLeft", 
      "pairIndex", 
      "hitPoint", 
      "isFlying", 
      "isDebris"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController.delCrashedTrack

- Kind: method
- Signature: (self, isLeft, pairIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isLeft", 
      "pairIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController.getPairsCnt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController.getTrackStates

- Kind: method
- Signature: (self, isLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController.hasDebris

- Kind: method
- Signature: (self, isLeft, pairIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isLeft", 
      "pairIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController.isLeftTrackBroken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController.isRightTrackBroken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController.receiveShotImpulse

- Kind: method
- Signature: (self, direction, impulse)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "direction", 
      "impulse"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController.setVehicle

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController.setVisible

- Kind: method
- Signature: (self, visibilityMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visibilityMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.CrashedTracksSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Activate", 
    "Deactivate", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### vehicle_systems.components.CrashedTracks.CrashedTracksSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/CrashedTracks.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### vehicle_systems.components.CrashedTracks.MAIN_TRACK_PAIR_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_systems.components.CrashedTracks.ModelsSetParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ModelsSetParams(skin, state, attachments)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "attachments", 
    "skin", 
    "state"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_systems.components.CrashedTracks.ModelsSetParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.ModelsSetParams", 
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

### vehicle_systems.components.CrashedTracks.ModelsSetParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ModelsSetParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.ModelsSetParams", 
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

### vehicle_systems.components.CrashedTracks.ModelsSetParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ModelsSetParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.ModelsSetParams", 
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

### vehicle_systems.components.CrashedTracks.ModelsSetParams.attachments

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.CrashedTracks.ModelsSetParams"
}

### vehicle_systems.components.CrashedTracks.ModelsSetParams.skin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.CrashedTracks.ModelsSetParams"
}

### vehicle_systems.components.CrashedTracks.ModelsSetParams.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.CrashedTracks.ModelsSetParams"
}

### vehicle_systems.components.CrashedTracks.TankPartNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.CrashedTracks.TankPartNames.getActualNodeNameByPartName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.TankPartNames", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "partName", 
      "isAlive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.TankPartNames", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.TrackState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TrackState(isBroken, hitPoint, isDebris)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "hitPoint", 
    "isBroken", 
    "isDebris"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_systems.components.CrashedTracks.TrackState._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.TrackState", 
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

### vehicle_systems.components.CrashedTracks.TrackState._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TrackState object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.TrackState", 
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

### vehicle_systems.components.CrashedTracks.TrackState._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TrackState object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.TrackState", 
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

### vehicle_systems.components.CrashedTracks.TrackState.hitPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.CrashedTracks.TrackState"
}

### vehicle_systems.components.CrashedTracks.TrackState.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.CrashedTracks.TrackState"
}

### vehicle_systems.components.CrashedTracks.TrackState.isDebris

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.CrashedTracks.TrackState"
}

### vehicle_systems.components.CrashedTracks._TRACK_SIDE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LEFT", 
    "RIGHT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.CrashedTracks.getPartModelsFromDesc

- Kind: function
- Signature: (vehicleDesc, modelsSetParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDesc", 
      "modelsSetParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.loadingPriority

- Kind: function
- Signature: (vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/stricted_loading.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.CrashedTracks.lrange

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

### vehicle_systems.components.CrashedTracks.makeCallbackWeak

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

### vehicle_systems.components.CrashedTracks.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 127, 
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

- vehicle_systems.components.CrashedTracks.CHASSIS_ITEM_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.CrashedTracks.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__applyVisibilityMask (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__getEmptyTrackStates (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__hasCrashedTracks (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__isBrokenButDebris (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__loadModel (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__onModelLoaded (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__reset (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__resetBrokenTracks (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__setCrashedTrack (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__setupTrackAssembler (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__setupTracksHiding (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.CrashedTracksController.activate (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.CrashedTracksController.addCrashedTrack (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.CrashedTracksController.deactivate (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.CrashedTracksController.delCrashedTrack (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.CrashedTracksController.destroy (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.CrashedTracksController.getPairsCnt (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.CrashedTracksController.getTrackStates (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.CrashedTracksController.hasDebris (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.CrashedTracksController.isLeftTrackBroken (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.CrashedTracksController.isRightTrackBroken (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.CrashedTracksController.receiveShotImpulse (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.CrashedTracksController.setVehicle (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.CrashedTracksController.setVisible (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksController — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.CrashedTracks.CrashedTracksSystem — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.CrashedTracksSystem.update (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.CrashedTracksSystem — INHERITS → CGF.System (Runtime class __bases__)
- vehicle_systems.components.CrashedTracks.ModelsSetParams — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.ModelsSetParams._asdict (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.ModelsSetParams — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.ModelsSetParams._make (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.ModelsSetParams — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.ModelsSetParams._replace (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.ModelsSetParams — DECLARES_PROPERTY → vehicle_systems.components.CrashedTracks.ModelsSetParams.attachments (Runtime property descriptor)
- vehicle_systems.components.CrashedTracks.ModelsSetParams — DECLARES_PROPERTY → vehicle_systems.components.CrashedTracks.ModelsSetParams.skin (Runtime property descriptor)
- vehicle_systems.components.CrashedTracks.ModelsSetParams — DECLARES_PROPERTY → vehicle_systems.components.CrashedTracks.ModelsSetParams.state (Runtime property descriptor)
- vehicle_systems.components.CrashedTracks.ModelsSetParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.components.CrashedTracks.TankPartNames — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.TankPartNames — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.TankPartNames.getIdx (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.TankPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.CrashedTracks.TrackState — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.TrackState._asdict (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.TrackState — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.TrackState._make (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.TrackState — DECLARES_METHOD → vehicle_systems.components.CrashedTracks.TrackState._replace (Runtime class dictionary)
- vehicle_systems.components.CrashedTracks.TrackState — DECLARES_PROPERTY → vehicle_systems.components.CrashedTracks.TrackState.hitPoint (Runtime property descriptor)
- vehicle_systems.components.CrashedTracks.TrackState — DECLARES_PROPERTY → vehicle_systems.components.CrashedTracks.TrackState.isBroken (Runtime property descriptor)
- vehicle_systems.components.CrashedTracks.TrackState — DECLARES_PROPERTY → vehicle_systems.components.CrashedTracks.TrackState.isDebris (Runtime property descriptor)
- vehicle_systems.components.CrashedTracks.TrackState — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.components.CrashedTracks._TRACK_SIDE — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.CrashedTracks — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicle_systems.components.CrashedTracks — IMPORTS → CGF (Runtime module namespace reference)
- vehicle_systems.components.CrashedTracks — IMPORTS → Math (Runtime module namespace reference)
- vehicle_systems.components.CrashedTracks — IMPORTS → Vehicular (Runtime module namespace reference)
- vehicle_systems.components.CrashedTracks — IMPORTS → math_utils (Runtime module namespace reference)
- vehicle_systems.components.CrashedTracks — IMPORTS → vehicle_systems.model_assembler (Runtime module namespace reference)
- vehicle_systems.components.CrashedTracks — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:17Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 53 relationships.
