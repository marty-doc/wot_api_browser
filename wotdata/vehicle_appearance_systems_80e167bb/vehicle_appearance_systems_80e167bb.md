# vehicle_appearance.systems runtime API

- Module: vehicle_appearance.systems
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:12Z
- Symbols: 161
- Resources: 0

## Runtime symbols

### vehicle_appearance.systems

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ActivateContext", 
    "BigWorld", 
    "CGF", 
    "CommonTankAppearanceActivateSystem", 
    "CommonTankAppearanceUpdateSystem", 
    "CompoundAppearanceDirtUpdateSystem", 
    "CrashedTracksController", 
    "CustomEffectManager", 
    "DeactivateContext", 
    "DestroyContext", 
    "Highlighter", 
    "HullAimingController", 
    "SiegeEffectsController", 
    "UpdateContext", 
    "UpdateDirtContext", 
    "VehicleAppearanceComponent", 
    "VehicleShadowManager", 
    "Vehicular", 
    "_logger", 
    "absolute_import", 
    "appearance_constants", 
    "logging", 
    "typing"
  ]
}

### vehicle_appearance.systems.ActivateContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ActivateContext(gameTime, appearanceComponent, collisions, lodCalculator, generalWheelsAnimator, tankWheelsAnimator, flyingInfoProvider, engineAudition, hullAimingController, detailedEngineState, dirtComponent, gearbox, suspension, leveredSuspension, collisionObstaclesCollector, tessellationCollisionSensor, suspensionSound, waterSensor, vehicleTracks, vehicleTraces, trackNodesAnimator, customEffectManager, terrainMatKindSensor, frictionAudition, crashedTracksController, highlighter)

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "appearanceComponent", 
    "collisionObstaclesCollector", 
    "collisions", 
    "crashedTracksController", 
    "customEffectManager", 
    "detailedEngineState", 
    "dirtComponent", 
    "engineAudition", 
    "flyingInfoProvider", 
    "frictionAudition", 
    "gameTime", 
    "gearbox", 
    "generalWheelsAnimator", 
    "highlighter", 
    "hullAimingController", 
    "leveredSuspension", 
    "lodCalculator", 
    "suspension", 
    "suspensionSound", 
    "tankWheelsAnimator", 
    "terrainMatKindSensor", 
    "tessellationCollisionSensor", 
    "trackNodesAnimator", 
    "vehicleTraces", 
    "vehicleTracks", 
    "waterSensor"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_appearance.systems.ActivateContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.ActivateContext", 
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

### vehicle_appearance.systems.ActivateContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ActivateContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.ActivateContext", 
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

### vehicle_appearance.systems.ActivateContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ActivateContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.ActivateContext", 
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

### vehicle_appearance.systems.ActivateContext.appearanceComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

### vehicle_appearance.systems.ActivateContext.collisionObstaclesCollector

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 14

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

### vehicle_appearance.systems.ActivateContext.collisions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

### vehicle_appearance.systems.ActivateContext.crashedTracksController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 24

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

### vehicle_appearance.systems.ActivateContext.customEffectManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 21

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

### vehicle_appearance.systems.ActivateContext.detailedEngineState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

### vehicle_appearance.systems.ActivateContext.dirtComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

### vehicle_appearance.systems.ActivateContext.engineAudition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

### vehicle_appearance.systems.ActivateContext.flyingInfoProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

### vehicle_appearance.systems.ActivateContext.frictionAudition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 23

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

### vehicle_appearance.systems.ActivateContext.gameTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

### vehicle_appearance.systems.ActivateContext.gearbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 11

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

### vehicle_appearance.systems.ActivateContext.generalWheelsAnimator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

### vehicle_appearance.systems.ActivateContext.highlighter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 25

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

### vehicle_appearance.systems.ActivateContext.hullAimingController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

### vehicle_appearance.systems.ActivateContext.leveredSuspension

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 13

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

### vehicle_appearance.systems.ActivateContext.lodCalculator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

### vehicle_appearance.systems.ActivateContext.suspension

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 12

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

### vehicle_appearance.systems.ActivateContext.suspensionSound

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 16

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

### vehicle_appearance.systems.ActivateContext.tankWheelsAnimator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

### vehicle_appearance.systems.ActivateContext.terrainMatKindSensor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 22

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

### vehicle_appearance.systems.ActivateContext.tessellationCollisionSensor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 15

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

### vehicle_appearance.systems.ActivateContext.trackNodesAnimator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 20

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

### vehicle_appearance.systems.ActivateContext.vehicleTraces

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 19

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

### vehicle_appearance.systems.ActivateContext.vehicleTracks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 18

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

### vehicle_appearance.systems.ActivateContext.waterSensor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 17

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.ActivateContext"
}

### vehicle_appearance.systems.CommonTankAppearanceActivateSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Activate", 
    "Create", 
    "Deactivate", 
    "Reactions", 
    "Remove", 
    "_CommonTankAppearanceActivateSystem__activateAppearance", 
    "_CommonTankAppearanceActivateSystem__deactivateAppearance", 
    "_CommonTankAppearanceActivateSystem__destroyAppearance", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### vehicle_appearance.systems.CommonTankAppearanceActivateSystem._CommonTankAppearanceActivateSystem__activateAppearance

- Kind: method
- Signature: (self, reactions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CommonTankAppearanceActivateSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reactions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/systems.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.CommonTankAppearanceActivateSystem._CommonTankAppearanceActivateSystem__deactivateAppearance

- Kind: method
- Signature: (self, reactions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CommonTankAppearanceActivateSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reactions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/systems.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.CommonTankAppearanceActivateSystem._CommonTankAppearanceActivateSystem__destroyAppearance

- Kind: method
- Signature: (self, reactions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CommonTankAppearanceActivateSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reactions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/systems.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.CommonTankAppearanceActivateSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CommonTankAppearanceActivateSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/systems.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.CommonTankAppearanceUpdateSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "Reactions", 
    "UpdateIterate", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### vehicle_appearance.systems.CommonTankAppearanceUpdateSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CommonTankAppearanceUpdateSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/systems.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.CompoundAppearanceDirtUpdateSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "Reactions", 
    "UpdateIterate", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### vehicle_appearance.systems.CompoundAppearanceDirtUpdateSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CompoundAppearanceDirtUpdateSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_appearance/systems.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.CrashedTracksController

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

### vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__applyVisibilityMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController", 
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

### vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__getEmptyTrackStates

- Kind: method
- Signature: (self, pairsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController", 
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

### vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__hasCrashedTracks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController", 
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

### vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__isBrokenButDebris

- Kind: method
- Signature: (self, side, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController", 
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

### vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__loadModel

- Kind: method
- Signature: (self, trackAssembler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController", 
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

### vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__onModelLoaded

- Kind: method
- Signature: (self, resources)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController", 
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

### vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController", 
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

### vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__resetBrokenTracks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController", 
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

### vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__setCrashedTrack

- Kind: method
- Signature: (self, isLeft, pairIndex, isBroken, hitPoint, isDebris)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController", 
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

### vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__setupTrackAssembler

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController", 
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

### vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__setupTracksHiding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController", 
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

### vehicle_appearance.systems.CrashedTracksController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController", 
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

### vehicle_appearance.systems.CrashedTracksController.addCrashedTrack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController", 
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

### vehicle_appearance.systems.CrashedTracksController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController", 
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

### vehicle_appearance.systems.CrashedTracksController.delCrashedTrack

- Kind: method
- Signature: (self, isLeft, pairIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController", 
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

### vehicle_appearance.systems.CrashedTracksController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController", 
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

### vehicle_appearance.systems.CrashedTracksController.getPairsCnt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController", 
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

### vehicle_appearance.systems.CrashedTracksController.getTrackStates

- Kind: method
- Signature: (self, isLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController", 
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

### vehicle_appearance.systems.CrashedTracksController.hasDebris

- Kind: method
- Signature: (self, isLeft, pairIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController", 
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

### vehicle_appearance.systems.CrashedTracksController.isLeftTrackBroken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController", 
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

### vehicle_appearance.systems.CrashedTracksController.isRightTrackBroken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController", 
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

### vehicle_appearance.systems.CrashedTracksController.receiveShotImpulse

- Kind: method
- Signature: (self, direction, impulse)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController", 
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

### vehicle_appearance.systems.CrashedTracksController.setVehicle

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController", 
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

### vehicle_appearance.systems.CrashedTracksController.setVisible

- Kind: method
- Signature: (self, visibilityMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CrashedTracksController", 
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

### vehicle_appearance.systems.CustomEffectManager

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

### vehicle_appearance.systems.CustomEffectManager._CustomEffectManager__correctWaterNodes

- Kind: method
- Signature: (self, waterSensor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager", 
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

### vehicle_appearance.systems.CustomEffectManager._CustomEffectManager__createChassisCenterNodes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager", 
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

### vehicle_appearance.systems.CustomEffectManager._CustomEffectManager__getScrollParams

- Kind: method
- Signature: (trackScrolldelta, hasContact, matKindsUnderTrack, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager", 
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

### vehicle_appearance.systems.CustomEffectManager.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager", 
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

### vehicle_appearance.systems.CustomEffectManager.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager", 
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

### vehicle_appearance.systems.CustomEffectManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager", 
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

### vehicle_appearance.systems.CustomEffectManager.disableDefaultSelectors

- Kind: method
- Signature: (self, disableChassis, disableHull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager", 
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

### vehicle_appearance.systems.CustomEffectManager.disableSelectors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager", 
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

### vehicle_appearance.systems.CustomEffectManager.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager", 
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

### vehicle_appearance.systems.CustomEffectManager.enableSelectors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager", 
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

### vehicle_appearance.systems.CustomEffectManager.getParameter

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager", 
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

### vehicle_appearance.systems.CustomEffectManager.onGearUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager", 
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

### vehicle_appearance.systems.CustomEffectManager.remapNode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager", 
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

### vehicle_appearance.systems.CustomEffectManager.scheduleResetForEffect

- Kind: method
- Signature: (self, varName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager", 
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

### vehicle_appearance.systems.CustomEffectManager.setVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager", 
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

### vehicle_appearance.systems.CustomEffectManager.setWheelsData

- Kind: method
- Signature: (self, typeDescriptor, wheelsAnimator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager", 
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

### vehicle_appearance.systems.CustomEffectManager.update

- Kind: method
- Signature: (self, wheelsAnimator, engineState, waterSensor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.CustomEffectManager", 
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

### vehicle_appearance.systems.CustomEffectManager.variables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.CustomEffectManager"
}

### vehicle_appearance.systems.DeactivateContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

DeactivateContext(appearanceComponent, collisions, shadowManager, flyingInfoProvider)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "appearanceComponent", 
    "collisions", 
    "flyingInfoProvider", 
    "shadowManager"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_appearance.systems.DeactivateContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.DeactivateContext", 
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

### vehicle_appearance.systems.DeactivateContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new DeactivateContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.DeactivateContext", 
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

### vehicle_appearance.systems.DeactivateContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new DeactivateContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.DeactivateContext", 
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

### vehicle_appearance.systems.DeactivateContext.appearanceComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.DeactivateContext"
}

### vehicle_appearance.systems.DeactivateContext.collisions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.DeactivateContext"
}

### vehicle_appearance.systems.DeactivateContext.flyingInfoProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.DeactivateContext"
}

### vehicle_appearance.systems.DeactivateContext.shadowManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.DeactivateContext"
}

### vehicle_appearance.systems.DestroyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

DestroyContext(appearanceComponent, vehicleTracks)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "appearanceComponent", 
    "vehicleTracks"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_appearance.systems.DestroyContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.DestroyContext", 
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

### vehicle_appearance.systems.DestroyContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new DestroyContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.DestroyContext", 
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

### vehicle_appearance.systems.DestroyContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new DestroyContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.DestroyContext", 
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

### vehicle_appearance.systems.DestroyContext.appearanceComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.DestroyContext"
}

### vehicle_appearance.systems.DestroyContext.vehicleTracks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.DestroyContext"
}

### vehicle_appearance.systems.Highlighter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "HIGHLIGHT_DISABLED", 
    "HIGHLIGHT_OFF", 
    "HIGHLIGHT_ON", 
    "HIGHLIGHT_SIMPLE", 
    "HIGHLIGHT_SUSPENDED", 
    "_Highlighter__doHighlightOperation", 
    "_Highlighter__getVehicle", 
    "_Highlighter__removeHighlightComponent", 
    "_Highlighter__updateHighlightComponent", 
    "activate", 
    "deactivate", 
    "destroy", 
    "domain", 
    "highlight", 
    "isDisabled", 
    "isOn", 
    "isSimpleEdge", 
    "removeHighlight", 
    "resumeHighlight", 
    "sessionProvider", 
    "setVehicle", 
    "setVehicleOwnership", 
    "status", 
    "suspendHighlight", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.systems.Highlighter._Highlighter__doHighlightOperation

- Kind: method
- Signature: (self, vehicle, status, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.Highlighter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "status", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.Highlighter._Highlighter__getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.Highlighter._Highlighter__removeHighlightComponent

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.Highlighter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.Highlighter._Highlighter__updateHighlightComponent

- Kind: method
- Signature: (self, vehicle, status, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.Highlighter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "status", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.Highlighter.activate

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.Highlighter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.Highlighter.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.Highlighter.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.Highlighter.highlight

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.Highlighter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "enable", 
      "forceSimpleEdge", 
      "afterSuspend"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.Highlighter.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.Highlighter"
}

### vehicle_appearance.systems.Highlighter.isOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.Highlighter"
}

### vehicle_appearance.systems.Highlighter.isSimpleEdge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.Highlighter"
}

### vehicle_appearance.systems.Highlighter.removeHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.Highlighter.resumeHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.Highlighter.setVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.Highlighter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.Highlighter.setVehicleOwnership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.Highlighter.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.Highlighter"
}

### vehicle_appearance.systems.Highlighter.suspendHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.HullAimingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "deactivate", 
    "destroy", 
    "domain", 
    "onSiegeStateChanged", 
    "setData", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.systems.HullAimingController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.HullAimingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/hull_aiming_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.HullAimingController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.HullAimingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/hull_aiming_controller.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.HullAimingController.onSiegeStateChanged

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.HullAimingController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/hull_aiming_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.HullAimingController.setData

- Kind: method
- Signature: (self, vehicleFilter, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.HullAimingController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleFilter", 
      "vehicleDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/hull_aiming_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.SiegeEffectsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "SIEGE_IMPULSE", 
    "SIEGE_PROGRESS_NAME", 
    "SIEGE_START_NAME", 
    "_SiegeEffectsController__shake", 
    "destroy", 
    "domain", 
    "onSiegeStateChanged", 
    "tick", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.systems.SiegeEffectsController._SiegeEffectsController__shake

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.SiegeEffectsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/siegeEffectsController.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.SiegeEffectsController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.SiegeEffectsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/siegeEffectsController.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.SiegeEffectsController.onSiegeStateChanged

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.SiegeEffectsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/siegeEffectsController.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.SiegeEffectsController.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.SiegeEffectsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/siegeEffectsController.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.UpdateContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

UpdateContext(appearanceComponent, lodCalculator, collisions, waterSensor, generalWheelsAnimator, tankWheelsAnimator, customEffectManager, detailedEngineState, vehicleTraces, terrainMatKindSensor, siegeEffects)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "appearanceComponent", 
    "collisions", 
    "customEffectManager", 
    "detailedEngineState", 
    "generalWheelsAnimator", 
    "lodCalculator", 
    "siegeEffects", 
    "tankWheelsAnimator", 
    "terrainMatKindSensor", 
    "vehicleTraces", 
    "waterSensor"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_appearance.systems.UpdateContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.UpdateContext", 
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

### vehicle_appearance.systems.UpdateContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new UpdateContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.UpdateContext", 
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

### vehicle_appearance.systems.UpdateContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new UpdateContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.UpdateContext", 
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

### vehicle_appearance.systems.UpdateContext.appearanceComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateContext"
}

### vehicle_appearance.systems.UpdateContext.collisions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateContext"
}

### vehicle_appearance.systems.UpdateContext.customEffectManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateContext"
}

### vehicle_appearance.systems.UpdateContext.detailedEngineState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateContext"
}

### vehicle_appearance.systems.UpdateContext.generalWheelsAnimator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateContext"
}

### vehicle_appearance.systems.UpdateContext.lodCalculator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateContext"
}

### vehicle_appearance.systems.UpdateContext.siegeEffects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateContext"
}

### vehicle_appearance.systems.UpdateContext.tankWheelsAnimator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateContext"
}

### vehicle_appearance.systems.UpdateContext.terrainMatKindSensor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateContext"
}

### vehicle_appearance.systems.UpdateContext.vehicleTraces

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateContext"
}

### vehicle_appearance.systems.UpdateContext.waterSensor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateContext"
}

### vehicle_appearance.systems.UpdateDirtContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

UpdateDirtContext(gameTime, appearanceComponent, lodCalculator, dirtComponent, waterSensor)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "appearanceComponent", 
    "dirtComponent", 
    "gameTime", 
    "lodCalculator", 
    "waterSensor"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_appearance.systems.UpdateDirtContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.UpdateDirtContext", 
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

### vehicle_appearance.systems.UpdateDirtContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new UpdateDirtContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.UpdateDirtContext", 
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

### vehicle_appearance.systems.UpdateDirtContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new UpdateDirtContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.UpdateDirtContext", 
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

### vehicle_appearance.systems.UpdateDirtContext.appearanceComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateDirtContext"
}

### vehicle_appearance.systems.UpdateDirtContext.dirtComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateDirtContext"
}

### vehicle_appearance.systems.UpdateDirtContext.gameTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateDirtContext"
}

### vehicle_appearance.systems.UpdateDirtContext.lodCalculator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateDirtContext"
}

### vehicle_appearance.systems.UpdateDirtContext.waterSensor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_appearance.systems.UpdateDirtContext"
}

### vehicle_appearance.systems.VehicleAppearanceComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "domain", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.systems.VehicleShadowManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "activate", 
    "changeCameraMode", 
    "changePlayerTarget", 
    "deactivate", 
    "domain", 
    "reattachCompoundModel", 
    "registerCompoundModel", 
    "unregisterCompoundModel", 
    "updatePlayerTarget", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_appearance.systems.VehicleShadowManager.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.VehicleShadowManager.changeCameraMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cameraMode", 
      "currentVehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.VehicleShadowManager.changePlayerTarget

- Kind: method
- Signature: (self, isStatic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isStatic"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.VehicleShadowManager.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.VehicleShadowManager.reattachCompoundModel

- Kind: method
- Signature: (self, vehicle, oldCompoundModel, newCompoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "oldCompoundModel", 
      "newCompoundModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.VehicleShadowManager.registerCompoundModel

- Kind: method
- Signature: (self, compoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compoundModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.VehicleShadowManager.unregisterCompoundModel

- Kind: method
- Signature: (self, compoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compoundModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems.VehicleShadowManager.updatePlayerTarget

- Kind: method
- Signature: (self, compoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_appearance.systems.VehicleShadowManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compoundModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_shadow_manager.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_appearance.systems._logger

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

- vehicle_appearance.systems.ActivateContext — DECLARES_METHOD → vehicle_appearance.systems.ActivateContext._asdict (Runtime class dictionary)
- vehicle_appearance.systems.ActivateContext — DECLARES_METHOD → vehicle_appearance.systems.ActivateContext._make (Runtime class dictionary)
- vehicle_appearance.systems.ActivateContext — DECLARES_METHOD → vehicle_appearance.systems.ActivateContext._replace (Runtime class dictionary)
- vehicle_appearance.systems.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.ActivateContext.appearanceComponent (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.ActivateContext.collisionObstaclesCollector (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.ActivateContext.collisions (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.ActivateContext.crashedTracksController (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.ActivateContext.customEffectManager (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.ActivateContext.detailedEngineState (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.ActivateContext.dirtComponent (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.ActivateContext.engineAudition (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.ActivateContext.flyingInfoProvider (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.ActivateContext.frictionAudition (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.ActivateContext.gameTime (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.ActivateContext.gearbox (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.ActivateContext.generalWheelsAnimator (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.ActivateContext.highlighter (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.ActivateContext.hullAimingController (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.ActivateContext.leveredSuspension (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.ActivateContext.lodCalculator (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.ActivateContext.suspension (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.ActivateContext.suspensionSound (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.ActivateContext.tankWheelsAnimator (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.ActivateContext.terrainMatKindSensor (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.ActivateContext.tessellationCollisionSensor (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.ActivateContext.trackNodesAnimator (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.ActivateContext.vehicleTraces (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.ActivateContext.vehicleTracks (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.ActivateContext.waterSensor (Runtime property descriptor)
- vehicle_appearance.systems.ActivateContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_appearance.systems.CommonTankAppearanceActivateSystem — DECLARES_METHOD → vehicle_appearance.systems.CommonTankAppearanceActivateSystem._CommonTankAppearanceActivateSystem__activateAppearance (Runtime class dictionary)
- vehicle_appearance.systems.CommonTankAppearanceActivateSystem — DECLARES_METHOD → vehicle_appearance.systems.CommonTankAppearanceActivateSystem._CommonTankAppearanceActivateSystem__deactivateAppearance (Runtime class dictionary)
- vehicle_appearance.systems.CommonTankAppearanceActivateSystem — DECLARES_METHOD → vehicle_appearance.systems.CommonTankAppearanceActivateSystem._CommonTankAppearanceActivateSystem__destroyAppearance (Runtime class dictionary)
- vehicle_appearance.systems.CommonTankAppearanceActivateSystem — DECLARES_METHOD → vehicle_appearance.systems.CommonTankAppearanceActivateSystem.update (Runtime class dictionary)
- vehicle_appearance.systems.CommonTankAppearanceActivateSystem — INHERITS → CGF.System (Runtime class __bases__)
- vehicle_appearance.systems.CommonTankAppearanceUpdateSystem — DECLARES_METHOD → vehicle_appearance.systems.CommonTankAppearanceUpdateSystem.update (Runtime class dictionary)
- vehicle_appearance.systems.CommonTankAppearanceUpdateSystem — INHERITS → CGF.System (Runtime class __bases__)
- vehicle_appearance.systems.CompoundAppearanceDirtUpdateSystem — DECLARES_METHOD → vehicle_appearance.systems.CompoundAppearanceDirtUpdateSystem.update (Runtime class dictionary)
- vehicle_appearance.systems.CompoundAppearanceDirtUpdateSystem — INHERITS → CGF.System (Runtime class __bases__)
- vehicle_appearance.systems.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__applyVisibilityMask (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__getEmptyTrackStates (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__hasCrashedTracks (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__isBrokenButDebris (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__loadModel (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__onModelLoaded (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__reset (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__resetBrokenTracks (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__setCrashedTrack (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__setupTrackAssembler (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.systems.CrashedTracksController._CrashedTracksController__setupTracksHiding (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.systems.CrashedTracksController.activate (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.systems.CrashedTracksController.addCrashedTrack (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.systems.CrashedTracksController.deactivate (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.systems.CrashedTracksController.delCrashedTrack (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.systems.CrashedTracksController.destroy (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.systems.CrashedTracksController.getPairsCnt (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.systems.CrashedTracksController.getTrackStates (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.systems.CrashedTracksController.hasDebris (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.systems.CrashedTracksController.isLeftTrackBroken (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.systems.CrashedTracksController.isRightTrackBroken (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.systems.CrashedTracksController.receiveShotImpulse (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.systems.CrashedTracksController.setVehicle (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController — DECLARES_METHOD → vehicle_appearance.systems.CrashedTracksController.setVisible (Runtime class dictionary)
- vehicle_appearance.systems.CrashedTracksController — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.systems.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.systems.CustomEffectManager._CustomEffectManager__correctWaterNodes (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.systems.CustomEffectManager._CustomEffectManager__createChassisCenterNodes (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.systems.CustomEffectManager._CustomEffectManager__getScrollParams (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.systems.CustomEffectManager.activate (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.systems.CustomEffectManager.deactivate (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.systems.CustomEffectManager.destroy (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.systems.CustomEffectManager.disableDefaultSelectors (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.systems.CustomEffectManager.disableSelectors (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.systems.CustomEffectManager.enable (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.systems.CustomEffectManager.enableSelectors (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.systems.CustomEffectManager.getParameter (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.systems.CustomEffectManager.onGearUp (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.systems.CustomEffectManager.remapNode (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.systems.CustomEffectManager.scheduleResetForEffect (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.systems.CustomEffectManager.setVehicle (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.systems.CustomEffectManager.setWheelsData (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager — DECLARES_METHOD → vehicle_appearance.systems.CustomEffectManager.update (Runtime class dictionary)
- vehicle_appearance.systems.CustomEffectManager — DECLARES_PROPERTY → vehicle_appearance.systems.CustomEffectManager.variables (Runtime property descriptor)
- vehicle_appearance.systems.CustomEffectManager — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.systems.DeactivateContext — DECLARES_METHOD → vehicle_appearance.systems.DeactivateContext._asdict (Runtime class dictionary)
- vehicle_appearance.systems.DeactivateContext — DECLARES_METHOD → vehicle_appearance.systems.DeactivateContext._make (Runtime class dictionary)
- vehicle_appearance.systems.DeactivateContext — DECLARES_METHOD → vehicle_appearance.systems.DeactivateContext._replace (Runtime class dictionary)
- vehicle_appearance.systems.DeactivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.DeactivateContext.appearanceComponent (Runtime property descriptor)
- vehicle_appearance.systems.DeactivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.DeactivateContext.collisions (Runtime property descriptor)
- vehicle_appearance.systems.DeactivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.DeactivateContext.flyingInfoProvider (Runtime property descriptor)
- vehicle_appearance.systems.DeactivateContext — DECLARES_PROPERTY → vehicle_appearance.systems.DeactivateContext.shadowManager (Runtime property descriptor)
- vehicle_appearance.systems.DeactivateContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_appearance.systems.DestroyContext — DECLARES_METHOD → vehicle_appearance.systems.DestroyContext._asdict (Runtime class dictionary)
- vehicle_appearance.systems.DestroyContext — DECLARES_METHOD → vehicle_appearance.systems.DestroyContext._make (Runtime class dictionary)
- vehicle_appearance.systems.DestroyContext — DECLARES_METHOD → vehicle_appearance.systems.DestroyContext._replace (Runtime class dictionary)
- vehicle_appearance.systems.DestroyContext — DECLARES_PROPERTY → vehicle_appearance.systems.DestroyContext.appearanceComponent (Runtime property descriptor)
- vehicle_appearance.systems.DestroyContext — DECLARES_PROPERTY → vehicle_appearance.systems.DestroyContext.vehicleTracks (Runtime property descriptor)
- vehicle_appearance.systems.DestroyContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_appearance.systems.Highlighter — DECLARES_METHOD → vehicle_appearance.systems.Highlighter._Highlighter__doHighlightOperation (Runtime class dictionary)
- vehicle_appearance.systems.Highlighter — DECLARES_METHOD → vehicle_appearance.systems.Highlighter._Highlighter__getVehicle (Runtime class dictionary)
- vehicle_appearance.systems.Highlighter — DECLARES_METHOD → vehicle_appearance.systems.Highlighter._Highlighter__removeHighlightComponent (Runtime class dictionary)
- vehicle_appearance.systems.Highlighter — DECLARES_METHOD → vehicle_appearance.systems.Highlighter._Highlighter__updateHighlightComponent (Runtime class dictionary)
- vehicle_appearance.systems.Highlighter — DECLARES_METHOD → vehicle_appearance.systems.Highlighter.activate (Runtime class dictionary)
- vehicle_appearance.systems.Highlighter — DECLARES_METHOD → vehicle_appearance.systems.Highlighter.deactivate (Runtime class dictionary)
- vehicle_appearance.systems.Highlighter — DECLARES_METHOD → vehicle_appearance.systems.Highlighter.destroy (Runtime class dictionary)
- vehicle_appearance.systems.Highlighter — DECLARES_METHOD → vehicle_appearance.systems.Highlighter.highlight (Runtime class dictionary)
- vehicle_appearance.systems.Highlighter — DECLARES_METHOD → vehicle_appearance.systems.Highlighter.removeHighlight (Runtime class dictionary)
- vehicle_appearance.systems.Highlighter — DECLARES_METHOD → vehicle_appearance.systems.Highlighter.resumeHighlight (Runtime class dictionary)
- vehicle_appearance.systems.Highlighter — DECLARES_METHOD → vehicle_appearance.systems.Highlighter.setVehicle (Runtime class dictionary)
- vehicle_appearance.systems.Highlighter — DECLARES_METHOD → vehicle_appearance.systems.Highlighter.setVehicleOwnership (Runtime class dictionary)
- vehicle_appearance.systems.Highlighter — DECLARES_METHOD → vehicle_appearance.systems.Highlighter.suspendHighlight (Runtime class dictionary)
- vehicle_appearance.systems.Highlighter — DECLARES_PROPERTY → vehicle_appearance.systems.Highlighter.isDisabled (Runtime property descriptor)
- vehicle_appearance.systems.Highlighter — DECLARES_PROPERTY → vehicle_appearance.systems.Highlighter.isOn (Runtime property descriptor)
- vehicle_appearance.systems.Highlighter — DECLARES_PROPERTY → vehicle_appearance.systems.Highlighter.isSimpleEdge (Runtime property descriptor)
- vehicle_appearance.systems.Highlighter — DECLARES_PROPERTY → vehicle_appearance.systems.Highlighter.status (Runtime property descriptor)
- vehicle_appearance.systems.Highlighter — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.systems.HullAimingController — DECLARES_METHOD → vehicle_appearance.systems.HullAimingController.deactivate (Runtime class dictionary)
- vehicle_appearance.systems.HullAimingController — DECLARES_METHOD → vehicle_appearance.systems.HullAimingController.destroy (Runtime class dictionary)
- vehicle_appearance.systems.HullAimingController — DECLARES_METHOD → vehicle_appearance.systems.HullAimingController.onSiegeStateChanged (Runtime class dictionary)
- vehicle_appearance.systems.HullAimingController — DECLARES_METHOD → vehicle_appearance.systems.HullAimingController.setData (Runtime class dictionary)
- vehicle_appearance.systems.HullAimingController — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.systems.SiegeEffectsController — DECLARES_METHOD → vehicle_appearance.systems.SiegeEffectsController._SiegeEffectsController__shake (Runtime class dictionary)
- vehicle_appearance.systems.SiegeEffectsController — DECLARES_METHOD → vehicle_appearance.systems.SiegeEffectsController.destroy (Runtime class dictionary)
- vehicle_appearance.systems.SiegeEffectsController — DECLARES_METHOD → vehicle_appearance.systems.SiegeEffectsController.onSiegeStateChanged (Runtime class dictionary)
- vehicle_appearance.systems.SiegeEffectsController — DECLARES_METHOD → vehicle_appearance.systems.SiegeEffectsController.tick (Runtime class dictionary)
- vehicle_appearance.systems.SiegeEffectsController — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.systems.UpdateContext — DECLARES_METHOD → vehicle_appearance.systems.UpdateContext._asdict (Runtime class dictionary)
- vehicle_appearance.systems.UpdateContext — DECLARES_METHOD → vehicle_appearance.systems.UpdateContext._make (Runtime class dictionary)
- vehicle_appearance.systems.UpdateContext — DECLARES_METHOD → vehicle_appearance.systems.UpdateContext._replace (Runtime class dictionary)
- vehicle_appearance.systems.UpdateContext — DECLARES_PROPERTY → vehicle_appearance.systems.UpdateContext.appearanceComponent (Runtime property descriptor)
- vehicle_appearance.systems.UpdateContext — DECLARES_PROPERTY → vehicle_appearance.systems.UpdateContext.collisions (Runtime property descriptor)
- vehicle_appearance.systems.UpdateContext — DECLARES_PROPERTY → vehicle_appearance.systems.UpdateContext.customEffectManager (Runtime property descriptor)
- vehicle_appearance.systems.UpdateContext — DECLARES_PROPERTY → vehicle_appearance.systems.UpdateContext.detailedEngineState (Runtime property descriptor)
- vehicle_appearance.systems.UpdateContext — DECLARES_PROPERTY → vehicle_appearance.systems.UpdateContext.generalWheelsAnimator (Runtime property descriptor)
- vehicle_appearance.systems.UpdateContext — DECLARES_PROPERTY → vehicle_appearance.systems.UpdateContext.lodCalculator (Runtime property descriptor)
- vehicle_appearance.systems.UpdateContext — DECLARES_PROPERTY → vehicle_appearance.systems.UpdateContext.siegeEffects (Runtime property descriptor)
- vehicle_appearance.systems.UpdateContext — DECLARES_PROPERTY → vehicle_appearance.systems.UpdateContext.tankWheelsAnimator (Runtime property descriptor)
- vehicle_appearance.systems.UpdateContext — DECLARES_PROPERTY → vehicle_appearance.systems.UpdateContext.terrainMatKindSensor (Runtime property descriptor)
- vehicle_appearance.systems.UpdateContext — DECLARES_PROPERTY → vehicle_appearance.systems.UpdateContext.vehicleTraces (Runtime property descriptor)
- vehicle_appearance.systems.UpdateContext — DECLARES_PROPERTY → vehicle_appearance.systems.UpdateContext.waterSensor (Runtime property descriptor)
- vehicle_appearance.systems.UpdateContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_appearance.systems.UpdateDirtContext — DECLARES_METHOD → vehicle_appearance.systems.UpdateDirtContext._asdict (Runtime class dictionary)
- vehicle_appearance.systems.UpdateDirtContext — DECLARES_METHOD → vehicle_appearance.systems.UpdateDirtContext._make (Runtime class dictionary)
- vehicle_appearance.systems.UpdateDirtContext — DECLARES_METHOD → vehicle_appearance.systems.UpdateDirtContext._replace (Runtime class dictionary)
- vehicle_appearance.systems.UpdateDirtContext — DECLARES_PROPERTY → vehicle_appearance.systems.UpdateDirtContext.appearanceComponent (Runtime property descriptor)
- vehicle_appearance.systems.UpdateDirtContext — DECLARES_PROPERTY → vehicle_appearance.systems.UpdateDirtContext.dirtComponent (Runtime property descriptor)
- vehicle_appearance.systems.UpdateDirtContext — DECLARES_PROPERTY → vehicle_appearance.systems.UpdateDirtContext.gameTime (Runtime property descriptor)
- vehicle_appearance.systems.UpdateDirtContext — DECLARES_PROPERTY → vehicle_appearance.systems.UpdateDirtContext.lodCalculator (Runtime property descriptor)
- vehicle_appearance.systems.UpdateDirtContext — DECLARES_PROPERTY → vehicle_appearance.systems.UpdateDirtContext.waterSensor (Runtime property descriptor)
- vehicle_appearance.systems.UpdateDirtContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_appearance.systems.VehicleAppearanceComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.systems.VehicleShadowManager — DECLARES_METHOD → vehicle_appearance.systems.VehicleShadowManager.activate (Runtime class dictionary)
- vehicle_appearance.systems.VehicleShadowManager — DECLARES_METHOD → vehicle_appearance.systems.VehicleShadowManager.changeCameraMode (Runtime class dictionary)
- vehicle_appearance.systems.VehicleShadowManager — DECLARES_METHOD → vehicle_appearance.systems.VehicleShadowManager.changePlayerTarget (Runtime class dictionary)
- vehicle_appearance.systems.VehicleShadowManager — DECLARES_METHOD → vehicle_appearance.systems.VehicleShadowManager.deactivate (Runtime class dictionary)
- vehicle_appearance.systems.VehicleShadowManager — DECLARES_METHOD → vehicle_appearance.systems.VehicleShadowManager.reattachCompoundModel (Runtime class dictionary)
- vehicle_appearance.systems.VehicleShadowManager — DECLARES_METHOD → vehicle_appearance.systems.VehicleShadowManager.registerCompoundModel (Runtime class dictionary)
- vehicle_appearance.systems.VehicleShadowManager — DECLARES_METHOD → vehicle_appearance.systems.VehicleShadowManager.unregisterCompoundModel (Runtime class dictionary)
- vehicle_appearance.systems.VehicleShadowManager — DECLARES_METHOD → vehicle_appearance.systems.VehicleShadowManager.updatePlayerTarget (Runtime class dictionary)
- vehicle_appearance.systems.VehicleShadowManager — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_appearance.systems — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_appearance.systems — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicle_appearance.systems — IMPORTS → CGF (Runtime module namespace reference)
- vehicle_appearance.systems — IMPORTS → Vehicular (Runtime module namespace reference)
- vehicle_appearance.systems — IMPORTS → logging (Runtime module namespace reference)
- vehicle_appearance.systems — IMPORTS → typing (Runtime module namespace reference)
- vehicle_appearance.systems — IMPORTS → vehicle_appearance.constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:12Z | runtime_introspection | Read-only REPL inventory: 161 symbols and 166 relationships.
