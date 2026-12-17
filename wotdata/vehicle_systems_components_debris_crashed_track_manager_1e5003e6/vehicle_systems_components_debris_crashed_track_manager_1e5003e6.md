# vehicle_systems.components.debris_crashed_track_manager runtime API

- Module: vehicle_systems.components.debris_crashed_track_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:17Z
- Symbols: 93
- Resources: 0

## Runtime symbols

### vehicle_systems.components.debris_crashed_track_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "CGF", 
    "CHASSIS_ITEM_TYPE", 
    "CrashedTracksController", 
    "CustomEffectManager", 
    "DebrisCrashedTrackComponent", 
    "DebrisCrashedTrackSystem", 
    "IS_CGF_DUMP", 
    "IS_EDITOR", 
    "MAIN_TRACK_PAIR_IDX", 
    "NodeRemapperComponent", 
    "TankSoundObjectsIndexes", 
    "VehiclePickupComponent", 
    "Vehicular", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "math_utils", 
    "partial", 
    "random", 
    "range", 
    "tankStructure", 
    "viewitems"
  ]
}

### vehicle_systems.components.debris_crashed_track_manager.CHASSIS_ITEM_TYPE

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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController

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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__applyVisibilityMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController", 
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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__getEmptyTrackStates

- Kind: method
- Signature: (self, pairsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController", 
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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__hasCrashedTracks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController", 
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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__isBrokenButDebris

- Kind: method
- Signature: (self, side, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController", 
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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__loadModel

- Kind: method
- Signature: (self, trackAssembler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController", 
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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__onModelLoaded

- Kind: method
- Signature: (self, resources)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController", 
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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController", 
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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__resetBrokenTracks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController", 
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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__setCrashedTrack

- Kind: method
- Signature: (self, isLeft, pairIndex, isBroken, hitPoint, isDebris)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController", 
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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__setupTrackAssembler

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController", 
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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__setupTracksHiding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController", 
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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController", 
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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.addCrashedTrack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController", 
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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController", 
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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.delCrashedTrack

- Kind: method
- Signature: (self, isLeft, pairIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController", 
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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController", 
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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.getPairsCnt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController", 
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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.getTrackStates

- Kind: method
- Signature: (self, isLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController", 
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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.hasDebris

- Kind: method
- Signature: (self, isLeft, pairIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController", 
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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.isLeftTrackBroken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController", 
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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.isRightTrackBroken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController", 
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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.receiveShotImpulse

- Kind: method
- Signature: (self, direction, impulse)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController", 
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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.setVehicle

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController", 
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

### vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.setVisible

- Kind: method
- Signature: (self, visibilityMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController", 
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

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_CustomEffectManager__correctWaterNodes", 
    "_CustomEffectManager__createChassisCenterNodes", 
    "_CustomEffectManager__getScrollParams", 
    "_DRAW_ORDER_IDX", 
    "_LEFT_TRACK", 
    "_RIGHT_TRACK", 
    "activate", 
    "deactivate", 
    "destroy", 
    "disableDefaultSelectors", 
    "disableSelectors", 
    "domain", 
    "enable", 
    "enableSelectors", 
    "getParameter", 
    "onGearUp", 
    "remapNode", 
    "scheduleResetForEffect", 
    "setVehicle", 
    "setWheelsData", 
    "update", 
    "userVisible", 
    "variables", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager._CustomEffectManager__correctWaterNodes

- Kind: method
- Signature: (self, waterSensor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "waterSensor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager._CustomEffectManager__createChassisCenterNodes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager._CustomEffectManager__getScrollParams

- Kind: method
- Signature: (trackScrolldelta, hasContact, matKindsUnderTrack, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "trackScrolldelta", 
      "hasContact", 
      "matKindsUnderTrack", 
      "direction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.disableDefaultSelectors

- Kind: method
- Signature: (self, disableChassis, disableHull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "disableChassis", 
      "disableHull"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.disableSelectors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enable", 
      "settingsFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.enableSelectors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.getParameter

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.onGearUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.remapNode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fromNode", 
      "toNode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.scheduleResetForEffect

- Kind: method
- Signature: (self, varName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "varName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.setVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.setWheelsData

- Kind: method
- Signature: (self, typeDescriptor, wheelsAnimator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "typeDescriptor", 
      "wheelsAnimator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.update

- Kind: method
- Signature: (self, wheelsAnimator, engineState, waterSensor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "wheelsAnimator", 
      "engineState", 
      "waterSensor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/CustomEffectManager.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.variables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager"
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "CURRENT_DEBRIS_COUNT", 
    "MAX_DEBRIS_COUNT", 
    "boundEffects", 
    "createDebrisGameObject", 
    "debrisDesc", 
    "debrisGameObject", 
    "domain", 
    "hitPoint", 
    "isLeft", 
    "isPlayer", 
    "modelsSet", 
    "pairIndex", 
    "removeDebrisGameObject", 
    "shouldCreateDebris", 
    "trackPairDesc", 
    "userVisible", 
    "vehicleDescriptor", 
    "vehicleFilter", 
    "vseVisible", 
    "wheelsGameObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.boundEffects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.createDebrisGameObject

- Kind: method
- Signature: (self, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_component.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.debrisDesc

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.debrisGameObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.hitPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.isLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.isPlayer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.modelsSet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.pairIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.removeDebrisGameObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_component.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.shouldCreateDebris

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.trackPairDesc

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.vehicleDescriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.vehicleFilter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.wheelsGameObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent"
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "Activated", 
    "AuditionAccess", 
    "CompositeTrackAccess", 
    "CrashedTracksControllerAccess", 
    "DEBRIS_MAX_LIFETIME", 
    "Deactivated", 
    "EffectActivated", 
    "EffectDeactivated", 
    "NodeAccess", 
    "PickupActivated", 
    "PickupDeactivated", 
    "RTPC_OUTER_TRACK_STATE", 
    "Reactions", 
    "SuspensionAccess", 
    "TrackAccess", 
    "TrackDebrisAccess", 
    "WheelsAccess", 
    "_DebrisCrashedTrackSystem__adjustTrackAudition", 
    "_DebrisCrashedTrackSystem__createDebris", 
    "_DebrisCrashedTrackSystem__forEachValidTrackGameObject", 
    "_DebrisCrashedTrackSystem__generateDestructionEffect", 
    "_DebrisCrashedTrackSystem__recreatePhysicalDestroyedTrack", 
    "_DebrisCrashedTrackSystem__recreatePhysicalDestroyedTracks", 
    "_DebrisCrashedTrackSystem__remapNodes", 
    "_DebrisCrashedTrackSystem__removePhysicalDestroyedTrack", 
    "_DebrisCrashedTrackSystem__removePhysicalDestroyedTracks", 
    "_DebrisCrashedTrackSystem__switchVehicleTrackVisibility", 
    "_DebrisCrashedTrackSystem__unmapNodes", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__adjustTrackAudition

- Kind: method
- Signature: (self, amountOfBrokenTracks, appearanceGo, auditionAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "amountOfBrokenTracks", 
      "appearanceGo", 
      "auditionAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_manager.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__createDebris

- Kind: method
- Signature: (self, track, debrisComponent, queue, tracksAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "track", 
      "debrisComponent", 
      "queue", 
      "tracksAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_manager.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__forEachValidTrackGameObject

- Kind: method
- Signature: (self, appearance, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appearance", 
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_manager.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__generateDestructionEffect

- Kind: method
- Signature: (self, debris)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "debris"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_manager.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__recreatePhysicalDestroyedTrack

- Kind: method
- Signature: (self, queue, compositeTrackAccess, debrisTrackAccess, tracksAccess, trackGO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "queue", 
      "compositeTrackAccess", 
      "debrisTrackAccess", 
      "tracksAccess", 
      "trackGO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_manager.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__recreatePhysicalDestroyedTracks

- Kind: method
- Signature: (self, appearance, queue, compositeTrackAccess, debrisTrackAccess, tracksAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "appearance", 
      "queue", 
      "compositeTrackAccess", 
      "debrisTrackAccess", 
      "tracksAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_manager.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__remapNodes

- Kind: method
- Signature: (self, debris, queue, remapperAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "debris", 
      "queue", 
      "remapperAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_manager.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__removePhysicalDestroyedTrack

- Kind: method
- Signature: (self, debrisTrackAccess, trackGO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "debrisTrackAccess", 
      "trackGO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_manager.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__removePhysicalDestroyedTracks

- Kind: method
- Signature: (self, appearance, debrisTrackAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appearance", 
      "debrisTrackAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_manager.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__switchVehicleTrackVisibility

- Kind: method
- Signature: (self, track, debris, isVisible, wheelsAccess, tracksAccess, compositeTrackAccess, debrisTrackAccess, suspensionAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "track", 
      "debris", 
      "isVisible", 
      "wheelsAccess", 
      "tracksAccess", 
      "compositeTrackAccess", 
      "debrisTrackAccess", 
      "suspensionAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_manager.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__unmapNodes

- Kind: method
- Signature: (self, debris, queue, remapperAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "debris", 
      "queue", 
      "remapperAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_manager.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/debris_crashed_track_manager.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.IS_CGF_DUMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### vehicle_systems.components.debris_crashed_track_manager.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### vehicle_systems.components.debris_crashed_track_manager.MAIN_TRACK_PAIR_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_systems.components.debris_crashed_track_manager.NodeRemapperComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "nodes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.debris_crashed_track_manager.NodeRemapperComponent.nodes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.NodeRemapperComponent"
}

### vehicle_systems.components.debris_crashed_track_manager.TankSoundObjectsIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CHASSIS", 
    "COUNT", 
    "ENGINE", 
    "GUN", 
    "HIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.debris_crashed_track_manager.VehiclePickupComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "MAX_ANGLE_DEVIATION", 
    "MAX_LIFETIME", 
    "appearance"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.debris_crashed_track_manager.VehiclePickupComponent.appearance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.VehiclePickupComponent"
}

### vehicle_systems.components.debris_crashed_track_manager._logger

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

### vehicle_systems.components.debris_crashed_track_manager.partial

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

### vehicle_systems.components.debris_crashed_track_manager.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### vehicle_systems.components.debris_crashed_track_manager.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.debris_crashed_track_manager.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.range"
}

### vehicle_systems.components.debris_crashed_track_manager.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.range"
}

### vehicle_systems.components.debris_crashed_track_manager.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.debris_crashed_track_manager.range"
}

### vehicle_systems.components.debris_crashed_track_manager.viewitems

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicle_systems.components.debris_crashed_track_manager.CHASSIS_ITEM_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__applyVisibilityMask (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__getEmptyTrackStates (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__hasCrashedTracks (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__isBrokenButDebris (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__loadModel (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__onModelLoaded (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__reset (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__resetBrokenTracks (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__setCrashedTrack (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__setupTrackAssembler (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController._CrashedTracksController__setupTracksHiding (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.activate (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.addCrashedTrack (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.deactivate (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.delCrashedTrack (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.destroy (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.getPairsCnt (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.getTrackStates (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.hasDebris (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.isLeftTrackBroken (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.isRightTrackBroken (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.receiveShotImpulse (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.setVehicle (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController.setVisible (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CrashedTracksController — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager._CustomEffectManager__correctWaterNodes (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager._CustomEffectManager__createChassisCenterNodes (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager._CustomEffectManager__getScrollParams (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.activate (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.deactivate (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.destroy (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.disableDefaultSelectors (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.disableSelectors (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.enable (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.enableSelectors (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.getParameter (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.onGearUp (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.remapNode (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.scheduleResetForEffect (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.setVehicle (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.setWheelsData (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.update (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager — DECLARES_PROPERTY → vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager.variables (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.CustomEffectManager — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.createDebrisGameObject (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.removeDebrisGameObject (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.boundEffects (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.debrisDesc (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.debrisGameObject (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.hitPoint (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.isLeft (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.isPlayer (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.modelsSet (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.pairIndex (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.shouldCreateDebris (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.trackPairDesc (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.vehicleDescriptor (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.vehicleFilter (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent — DECLARES_PROPERTY → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent.wheelsGameObject (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__adjustTrackAudition (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__createDebris (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__forEachValidTrackGameObject (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__generateDestructionEffect (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__recreatePhysicalDestroyedTrack (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__recreatePhysicalDestroyedTracks (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__remapNodes (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__removePhysicalDestroyedTrack (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__removePhysicalDestroyedTracks (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__switchVehicleTrackVisibility (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem._DebrisCrashedTrackSystem__unmapNodes (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem.update (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.DebrisCrashedTrackSystem — INHERITS → CGF.System (Runtime class __bases__)
- vehicle_systems.components.debris_crashed_track_manager.NodeRemapperComponent — DECLARES_PROPERTY → vehicle_systems.components.debris_crashed_track_manager.NodeRemapperComponent.nodes (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.NodeRemapperComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.debris_crashed_track_manager.TankSoundObjectsIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.debris_crashed_track_manager.VehiclePickupComponent — DECLARES_PROPERTY → vehicle_systems.components.debris_crashed_track_manager.VehiclePickupComponent.appearance (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.VehiclePickupComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.debris_crashed_track_manager.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.debris_crashed_track_manager.range — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.range._newrange__getitem_slice (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.range — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.range.count (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.range — DECLARES_METHOD → vehicle_systems.components.debris_crashed_track_manager.range.index (Runtime class dictionary)
- vehicle_systems.components.debris_crashed_track_manager.range — DECLARES_PROPERTY → vehicle_systems.components.debris_crashed_track_manager.range.start (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.range — DECLARES_PROPERTY → vehicle_systems.components.debris_crashed_track_manager.range.step (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.range — DECLARES_PROPERTY → vehicle_systems.components.debris_crashed_track_manager.range.stop (Runtime property descriptor)
- vehicle_systems.components.debris_crashed_track_manager.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- vehicle_systems.components.debris_crashed_track_manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_systems.components.debris_crashed_track_manager — IMPORTS → CGF (Runtime module namespace reference)
- vehicle_systems.components.debris_crashed_track_manager — IMPORTS → Vehicular (Runtime module namespace reference)
- vehicle_systems.components.debris_crashed_track_manager — IMPORTS → logging (Runtime module namespace reference)
- vehicle_systems.components.debris_crashed_track_manager — IMPORTS → math_utils (Runtime module namespace reference)
- vehicle_systems.components.debris_crashed_track_manager — IMPORTS → random (Runtime module namespace reference)
- vehicle_systems.components.debris_crashed_track_manager — IMPORTS → vehicle_systems.tankStructure (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:17Z | runtime_introspection | Read-only REPL inventory: 93 symbols and 94 relationships.
