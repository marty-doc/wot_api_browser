# vehicle_systems.components.CrashedTracks runtime API

- Module: vehicle_systems.components.CrashedTracks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:23Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### vehicle_systems.components.CrashedTracks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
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
  "attribute_count": 7, 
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
  "attribute_count": 34, 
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
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__getEmptyTrackStates

- Kind: method
- Signature: (self, pairsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__hasCrashedTracks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__isBrokenButDebris

- Kind: method
- Signature: (self, side, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__loadModel

- Kind: method
- Signature: (self, trackAssembler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__onModelLoaded

- Kind: method
- Signature: (self, resources)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__resetBrokenTracks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__setCrashedTrack

- Kind: method
- Signature: (self, isLeft, pairIndex, isBroken, hitPoint, isDebris)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__setupTrackAssembler

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController._CrashedTracksController__setupTracksHiding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController.addCrashedTrack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController.delCrashedTrack

- Kind: method
- Signature: (self, isLeft, pairIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController.getPairsCnt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController.getTrackStates

- Kind: method
- Signature: (self, isLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController.hasDebris

- Kind: method
- Signature: (self, isLeft, pairIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController.isLeftTrackBroken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController.isRightTrackBroken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController.receiveShotImpulse

- Kind: method
- Signature: (self, direction, impulse)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController.setVehicle

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

### vehicle_systems.components.CrashedTracks.CrashedTracksController.setVisible

- Kind: method
- Signature: (self, visibilityMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksController"
}

### vehicle_systems.components.CrashedTracks.CrashedTracksSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "vehicle_systems.components.CrashedTracks.CrashedTracksSystem"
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
  "attribute_count": 15, 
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
  "owner_class": "vehicle_systems.components.CrashedTracks.ModelsSetParams"
}

### vehicle_systems.components.CrashedTracks.ModelsSetParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ModelsSetParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.ModelsSetParams"
}

### vehicle_systems.components.CrashedTracks.ModelsSetParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ModelsSetParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.ModelsSetParams"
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
  "attribute_count": 11, 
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
  "owner_class": "vehicle_systems.components.CrashedTracks.TankPartNames"
}

### vehicle_systems.components.CrashedTracks.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.TankPartNames"
}

### vehicle_systems.components.CrashedTracks.TrackState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TrackState(isBroken, hitPoint, isDebris)

Attributes JSON:
{
  "attribute_count": 15, 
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
  "owner_class": "vehicle_systems.components.CrashedTracks.TrackState"
}

### vehicle_systems.components.CrashedTracks.TrackState._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TrackState object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.TrackState"
}

### vehicle_systems.components.CrashedTracks.TrackState._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TrackState object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.CrashedTracks.TrackState"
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
  "attribute_count": 6, 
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
  "callable": true
}

### vehicle_systems.components.CrashedTracks.loadingPriority

- Kind: function
- Signature: (vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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
  "callable": true
}

### vehicle_systems.components.CrashedTracks.makeCallbackWeak

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.components.CrashedTracks.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-13T12:37:23Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 53 relationships.
