# vehicle_systems.model_assembler runtime API

- Module: vehicle_systems.model_assembler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:24Z
- Symbols: 101
- Resources: 0

## Runtime symbols

### vehicle_systems.model_assembler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 82, 
  "attribute_names": [
    "AttachmentLogic", 
    "BigWorld", 
    "CGF", 
    "DEFAULT_MAX_LOD_PRIORITY", 
    "DecalMap", 
    "GenericComponents", 
    "HullAimingController", 
    "IS_DEVELOPMENT", 
    "IS_UE_EDITOR", 
    "Math", 
    "SoftException", 
    "SplineTracks", 
    "TankCollisionPartNames", 
    "TankNodeNames", 
    "TankPartIndexes", 
    "TankPartNames", 
    "TankRenderMode", 
    "VehicleDamageState", 
    "Vehicular", 
    "WWISE", 
    "_AREA_LOD_FOR_NONSIMPLE_TRACKS", 
    "_DEFAULT_LOD_INDEX", 
    "_INFINITY", 
    "_PHYSICAL_TRACKS_LOD_SETTINGS", 
    "_PHYSICAL_TRACKS_MAX_COUNT", 
    "_PHYSICAL_TRACKS_MAX_DISTANCE", 
    "_ROOT_NODE_NAME", 
    "_SPLINE_TRACKS_MAX_COUNT", 
    "_WHEEL_TO_TRACE_RATIO", 
    "_createNameListByTemplate", 
    "_logger", 
    "absolute_import", 
    "assembleBurnoutProcessor", 
    "assembleCollisionObstaclesCollector", 
    "assembleCustomLogicComponents", 
    "assembleDrivetrain", 
    "assembleGunLinkedNodesAnimator", 
    "assembleHullAimingController", 
    "assembleLeveredSuspensionIfNeed", 
    "assemblePhysicalTracks", 
    "assembleSimpleTracks", 
    "assembleSizePhysicalTrack", 
    "assembleSplineTracks", 
    "assembleSuspensionIfNeed", 
    "assembleSuspensionSound", 
    "assembleTerrainMatKindSensor", 
    "assembleTessellationCollisionSensor", 
    "assembleTracks", 
    "assembleTracksContext", 
    "assembleVehicleAudition", 
    "assembleVehicleTraces", 
    "assembleWaterSensor", 
    "attachModels", 
    "collisionIdxToTrackPairIdx", 
    "component_constants", 
    "createGeneralWheelsAnimator", 
    "createTankWheelsAnimator", 
    "createTrackNodesAnimator", 
    "createVehicleFilter", 
    "createWheelsAnimator", 
    "division", 
    "getCollisionModelsFromDesc", 
    "getPartModelsFromDesc", 
    "loadAppearancePrefab", 
    "logging", 
    "material_kinds", 
    "math", 
    "math_utils", 
    "namedtuple", 
    "partial", 
    "prepareCollisionAssembler", 
    "prepareCompoundAssembler", 
    "range", 
    "setLodSettings", 
    "setupCollisions", 
    "setupSplineTracks", 
    "setupTracksFashion", 
    "shared_components", 
    "trackPairIdxToCollisionIdx", 
    "typing", 
    "viewitems", 
    "weakref"
  ]
}

### vehicle_systems.model_assembler.AttachmentLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "FLAGS", 
    "FLAG_ANIMATION", 
    "FLAG_PART", 
    "PREFAB", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.model_assembler.DEFAULT_MAX_LOD_PRIORITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### vehicle_systems.model_assembler.HullAimingController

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

### vehicle_systems.model_assembler.HullAimingController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.model_assembler.HullAimingController", 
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

### vehicle_systems.model_assembler.HullAimingController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.model_assembler.HullAimingController", 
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

### vehicle_systems.model_assembler.HullAimingController.onSiegeStateChanged

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.model_assembler.HullAimingController", 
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

### vehicle_systems.model_assembler.HullAimingController.setData

- Kind: method
- Signature: (self, vehicleFilter, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.model_assembler.HullAimingController", 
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

### vehicle_systems.model_assembler.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### vehicle_systems.model_assembler.IS_UE_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### vehicle_systems.model_assembler.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### vehicle_systems.model_assembler.SplineTracks

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SplineTracks(left, right)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "left", 
    "right"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_systems.model_assembler.SplineTracks._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.model_assembler.SplineTracks", 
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

### vehicle_systems.model_assembler.SplineTracks._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SplineTracks object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_systems.model_assembler.SplineTracks", 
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

### vehicle_systems.model_assembler.SplineTracks._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SplineTracks object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_systems.model_assembler.SplineTracks", 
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

### vehicle_systems.model_assembler.SplineTracks.left

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.SplineTracks"
}

### vehicle_systems.model_assembler.SplineTracks.right

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.SplineTracks"
}

### vehicle_systems.model_assembler.TankCollisionPartNames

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
    "WHEEL", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.model_assembler.TankCollisionPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.model_assembler.TankCollisionPartNames", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.TankNodeNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "CHASSIS_MID_TRAIL", 
    "GUI", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL_FIRE_1", 
    "HULL_SWINGING", 
    "TRACK_LEFT_FRONT", 
    "TRACK_LEFT_MID", 
    "TRACK_LEFT_REAR", 
    "TRACK_LEFT_UP_FRONT", 
    "TRACK_LEFT_UP_REAR", 
    "TRACK_RIGHT_FRONT", 
    "TRACK_RIGHT_MID", 
    "TRACK_RIGHT_REAR", 
    "TRACK_RIGHT_UP_FRONT", 
    "TRACK_RIGHT_UP_REAR", 
    "TURRET_JOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.model_assembler.TankPartIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.model_assembler.TankPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.model_assembler.TankPartIndexes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.TankPartNames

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

### vehicle_systems.model_assembler.TankPartNames.getActualNodeNameByPartName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.model_assembler.TankPartNames", 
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

### vehicle_systems.model_assembler.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.model_assembler.TankPartNames", 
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

### vehicle_systems.model_assembler.TankRenderMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ARMOR_WIDTH_COLLISION", 
    "CLIENT_COLLISION", 
    "CRASH", 
    "CRASH_COLLISION", 
    "DISABLE", 
    "NORMAL", 
    "OVERLAY_COLLISION", 
    "SERVER_COLLISION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.model_assembler.VehicleDamageState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "MODEL_STATE_NAMES", 
    "_VehicleDamageState__healthToStateMap", 
    "_VehicleDamageState__stateToModelEffectsMap", 
    "effect", 
    "getState", 
    "getStateParams", 
    "isAlive", 
    "isCrewActive", 
    "isCrewDeath", 
    "isCurrentModelDamaged", 
    "isCurrentModelExploded", 
    "isCurrentModelUndamaged", 
    "isDamagedModel", 
    "isExplodedModel", 
    "isSubmersionDeath", 
    "isUndamagedModel", 
    "modelState", 
    "state", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.model_assembler.VehicleDamageState.effect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState"
}

### vehicle_systems.model_assembler.VehicleDamageState.getState

- Kind: method
- Signature: (health, isCrewActive, isUnderWater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "health", 
      "isCrewActive", 
      "isUnderWater"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_damage_state.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.VehicleDamageState.getStateParams

- Kind: method
- Signature: (state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_damage_state.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.VehicleDamageState.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState"
}

### vehicle_systems.model_assembler.VehicleDamageState.isCrewActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState"
}

### vehicle_systems.model_assembler.VehicleDamageState.isCrewDeath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState"
}

### vehicle_systems.model_assembler.VehicleDamageState.isCurrentModelDamaged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState"
}

### vehicle_systems.model_assembler.VehicleDamageState.isCurrentModelExploded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState"
}

### vehicle_systems.model_assembler.VehicleDamageState.isCurrentModelUndamaged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState"
}

### vehicle_systems.model_assembler.VehicleDamageState.isDamagedModel

- Kind: method
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_damage_state.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.VehicleDamageState.isExplodedModel

- Kind: method
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_damage_state.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.VehicleDamageState.isSubmersionDeath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState"
}

### vehicle_systems.model_assembler.VehicleDamageState.isUndamagedModel

- Kind: method
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_damage_state.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.VehicleDamageState.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState"
}

### vehicle_systems.model_assembler.VehicleDamageState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState"
}

### vehicle_systems.model_assembler.VehicleDamageState.update

- Kind: method
- Signature: (self, health, isCrewActive, isUnderWater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "health", 
      "isCrewActive", 
      "isUnderWater"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_damage_state.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler._AREA_LOD_FOR_NONSIMPLE_TRACKS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_systems.model_assembler._DEFAULT_LOD_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_systems.model_assembler._INFINITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_systems.model_assembler._PHYSICAL_TRACKS_LOD_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "maxLodDistance", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "maxPriority", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.components.shared_components.LodSettings"
}

### vehicle_systems.model_assembler._PHYSICAL_TRACKS_MAX_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_systems.model_assembler._PHYSICAL_TRACKS_MAX_DISTANCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_systems.model_assembler._ROOT_NODE_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### vehicle_systems.model_assembler._SPLINE_TRACKS_MAX_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicle_systems.model_assembler._WHEEL_TO_TRACE_RATIO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicle_systems.model_assembler._createNameListByTemplate

- Kind: function
- Signature: (startIndex, template, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "startIndex", 
      "template", 
      "count"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler._logger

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

### vehicle_systems.model_assembler.assembleBurnoutProcessor

- Kind: function
- Signature: (appearance, cgfQueue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "appearance", 
      "cgfQueue"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 1118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.assembleCollisionObstaclesCollector

- Kind: function
- Signature: (appearance, desc, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "appearance", 
      "desc", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 1085, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.assembleCustomLogicComponents

- Kind: function
- Signature: (appearance, typeDescriptor, attachments, modelAnimators, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "appearance", 
      "typeDescriptor", 
      "attachments", 
      "modelAnimators", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 1133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.assembleDrivetrain

- Kind: function
- Signature: (appearance, isPlayerVehicle, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "appearance", 
      "isPlayerVehicle", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.assembleGunLinkedNodesAnimator

- Kind: function
- Signature: (appearance, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "appearance", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.assembleHullAimingController

- Kind: function
- Signature: (appearance, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "appearance", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.assembleLeveredSuspensionIfNeed

- Kind: function
- Signature: (appearance, tessellationCollisionSensor, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "appearance", 
      "tessellationCollisionSensor", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.assemblePhysicalTracks

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "resourceRefs", 
      "trackPairsCount", 
      "appearance", 
      "tracks", 
      "instantWarmup", 
      "setupOnlyThickness"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 984, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.assembleSimpleTracks

- Kind: function
- Signature: (vehicleDesc, appearance, tracks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicleDesc", 
      "appearance", 
      "tracks"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 910, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.assembleSizePhysicalTrack

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "resourceRefs", 
      "resourceFormat", 
      "isLeft", 
      "trackPairsCount", 
      "appearance", 
      "tracks", 
      "instantWarmup", 
      "setupOnlyThickness"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 945, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.assembleSplineTracks

- Kind: function
- Signature: (vehicleDesc, appearance, splineTracksImpl, tracks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehicleDesc", 
      "appearance", 
      "splineTracksImpl", 
      "tracks"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.assembleSuspensionIfNeed

- Kind: function
- Signature: (appearance, collisionObstaclesCollector, tessellationCollisionSensor, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "appearance", 
      "collisionObstaclesCollector", 
      "tessellationCollisionSensor", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.assembleSuspensionSound

- Kind: function
- Signature: (appearance, isPlayer, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "appearance", 
      "isPlayer", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.assembleTerrainMatKindSensor

- Kind: function
- Signature: (appearance, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "appearance", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.assembleTessellationCollisionSensor

- Kind: function
- Signature: (appearance, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "appearance", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 1097, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.assembleTracks

- Kind: function
- Signature: (resourceRefs, vehicleDesc, appearance, splineTracksImpl, instantWarmup, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "resourceRefs", 
      "vehicleDesc", 
      "appearance", 
      "splineTracksImpl", 
      "instantWarmup", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 1043, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.assembleTracksContext

- Kind: function
- Signature: (vehicleDesc, appearance, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicleDesc", 
      "appearance", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.assembleVehicleAudition

- Kind: function
- Signature: (isPlayer, appearance, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "isPlayer", 
      "appearance", 
      "queue"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.assembleVehicleTraces

- Kind: function
- Signature: (appearance, vehicleFilter, wheelsAnimator, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "appearance", 
      "vehicleFilter", 
      "wheelsAnimator", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.assembleWaterSensor

- Kind: function
- Signature: (vehicleDesc, appearance, spaceID, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehicleDesc", 
      "appearance", 
      "spaceID", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.attachModels

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "assembler", 
      "vehicleDesc", 
      "modelsSetParams", 
      "isTurretDetached", 
      "renderMode", 
      "overlayCollision"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.collisionIdxToTrackPairIdx

- Kind: function
- Signature: (collisionIdx, typeDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "collisionIdx", 
      "typeDesc"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.createGeneralWheelsAnimator

- Kind: function
- Signature: (appearance, colliderType, typeDescriptor, wheelsState, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "appearance", 
      "colliderType", 
      "typeDescriptor", 
      "wheelsState", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.createTankWheelsAnimator

- Kind: function
- Signature: (appearance, typeDescriptor, splineTracks, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "appearance", 
      "typeDescriptor", 
      "splineTracks", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.createTrackNodesAnimator

- Kind: function
- Signature: (appearance, typeDescriptor, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "appearance", 
      "typeDescriptor", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.createVehicleFilter

- Kind: function
- Signature: (typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "typeDescriptor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.createWheelsAnimator

- Kind: function
- Signature: (appearance, colliderType, typeDescriptor, wheelsState, splineTracks, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "appearance", 
      "colliderType", 
      "typeDescriptor", 
      "wheelsState", 
      "splineTracks", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.getCollisionModelsFromDesc

- Kind: function
- Signature: (vehicleDesc, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDesc", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.getPartModelsFromDesc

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

### vehicle_systems.model_assembler.loadAppearancePrefab

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "prefab", 
      "appearance", 
      "postLoadCallback", 
      "removeOnDeath"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 1185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.namedtuple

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

### vehicle_systems.model_assembler.partial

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

### vehicle_systems.model_assembler.prepareCollisionAssembler

- Kind: function
- Signature: (vehicleDesc, isTurretDetached, worldID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicleDesc", 
      "isTurretDetached", 
      "worldID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.prepareCompoundAssembler

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "vehicleDesc", 
      "modelsSetParams", 
      "spaceID", 
      "isTurretDetached", 
      "lodIdx", 
      "skipMaterials", 
      "renderMode"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "0", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.range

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

### vehicle_systems.model_assembler.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.model_assembler.range", 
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

### vehicle_systems.model_assembler.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.model_assembler.range", 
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

### vehicle_systems.model_assembler.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.model_assembler.range", 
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

### vehicle_systems.model_assembler.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.range"
}

### vehicle_systems.model_assembler.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.range"
}

### vehicle_systems.model_assembler.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.range"
}

### vehicle_systems.model_assembler.setLodSettings

- Kind: function
- Signature: (appearance, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "appearance", 
      "component"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 1107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.setupCollisions

- Kind: function
- Signature: (vehicleDesc, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDesc", 
      "collisions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.setupSplineTracks

- Kind: function
- Signature: (fashion, vDesc, chassisModel, prereqs, modelsSet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "fashion", 
      "vDesc", 
      "chassisModel", 
      "prereqs", 
      "modelsSet"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.setupTracksFashion

- Kind: function
- Signature: (vehicleDesc, fashion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDesc", 
      "fashion"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 898, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.trackPairIdxToCollisionIdx

- Kind: function
- Signature: (trackPairIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "trackPairIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.model_assembler.viewitems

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

- vehicle_systems.model_assembler.AttachmentLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.model_assembler.HullAimingController — DECLARES_METHOD → vehicle_systems.model_assembler.HullAimingController.deactivate (Runtime class dictionary)
- vehicle_systems.model_assembler.HullAimingController — DECLARES_METHOD → vehicle_systems.model_assembler.HullAimingController.destroy (Runtime class dictionary)
- vehicle_systems.model_assembler.HullAimingController — DECLARES_METHOD → vehicle_systems.model_assembler.HullAimingController.onSiegeStateChanged (Runtime class dictionary)
- vehicle_systems.model_assembler.HullAimingController — DECLARES_METHOD → vehicle_systems.model_assembler.HullAimingController.setData (Runtime class dictionary)
- vehicle_systems.model_assembler.HullAimingController — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.model_assembler.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- vehicle_systems.model_assembler.SplineTracks — DECLARES_METHOD → vehicle_systems.model_assembler.SplineTracks._asdict (Runtime class dictionary)
- vehicle_systems.model_assembler.SplineTracks — DECLARES_METHOD → vehicle_systems.model_assembler.SplineTracks._make (Runtime class dictionary)
- vehicle_systems.model_assembler.SplineTracks — DECLARES_METHOD → vehicle_systems.model_assembler.SplineTracks._replace (Runtime class dictionary)
- vehicle_systems.model_assembler.SplineTracks — DECLARES_PROPERTY → vehicle_systems.model_assembler.SplineTracks.left (Runtime property descriptor)
- vehicle_systems.model_assembler.SplineTracks — DECLARES_PROPERTY → vehicle_systems.model_assembler.SplineTracks.right (Runtime property descriptor)
- vehicle_systems.model_assembler.SplineTracks — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.model_assembler.TankCollisionPartNames — DECLARES_METHOD → vehicle_systems.model_assembler.TankCollisionPartNames.getIdx (Runtime class dictionary)
- vehicle_systems.model_assembler.TankCollisionPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.model_assembler.TankNodeNames — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.model_assembler.TankPartIndexes — DECLARES_METHOD → vehicle_systems.model_assembler.TankPartIndexes.getName (Runtime class dictionary)
- vehicle_systems.model_assembler.TankPartIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.model_assembler.TankPartNames — DECLARES_METHOD → vehicle_systems.model_assembler.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- vehicle_systems.model_assembler.TankPartNames — DECLARES_METHOD → vehicle_systems.model_assembler.TankPartNames.getIdx (Runtime class dictionary)
- vehicle_systems.model_assembler.TankPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.model_assembler.TankRenderMode — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.model_assembler.VehicleDamageState — DECLARES_METHOD → vehicle_systems.model_assembler.VehicleDamageState.getState (Runtime class dictionary)
- vehicle_systems.model_assembler.VehicleDamageState — DECLARES_METHOD → vehicle_systems.model_assembler.VehicleDamageState.getStateParams (Runtime class dictionary)
- vehicle_systems.model_assembler.VehicleDamageState — DECLARES_METHOD → vehicle_systems.model_assembler.VehicleDamageState.isDamagedModel (Runtime class dictionary)
- vehicle_systems.model_assembler.VehicleDamageState — DECLARES_METHOD → vehicle_systems.model_assembler.VehicleDamageState.isExplodedModel (Runtime class dictionary)
- vehicle_systems.model_assembler.VehicleDamageState — DECLARES_METHOD → vehicle_systems.model_assembler.VehicleDamageState.isUndamagedModel (Runtime class dictionary)
- vehicle_systems.model_assembler.VehicleDamageState — DECLARES_METHOD → vehicle_systems.model_assembler.VehicleDamageState.update (Runtime class dictionary)
- vehicle_systems.model_assembler.VehicleDamageState — DECLARES_PROPERTY → vehicle_systems.model_assembler.VehicleDamageState.effect (Runtime property descriptor)
- vehicle_systems.model_assembler.VehicleDamageState — DECLARES_PROPERTY → vehicle_systems.model_assembler.VehicleDamageState.isAlive (Runtime property descriptor)
- vehicle_systems.model_assembler.VehicleDamageState — DECLARES_PROPERTY → vehicle_systems.model_assembler.VehicleDamageState.isCrewActive (Runtime property descriptor)
- vehicle_systems.model_assembler.VehicleDamageState — DECLARES_PROPERTY → vehicle_systems.model_assembler.VehicleDamageState.isCrewDeath (Runtime property descriptor)
- vehicle_systems.model_assembler.VehicleDamageState — DECLARES_PROPERTY → vehicle_systems.model_assembler.VehicleDamageState.isCurrentModelDamaged (Runtime property descriptor)
- vehicle_systems.model_assembler.VehicleDamageState — DECLARES_PROPERTY → vehicle_systems.model_assembler.VehicleDamageState.isCurrentModelExploded (Runtime property descriptor)
- vehicle_systems.model_assembler.VehicleDamageState — DECLARES_PROPERTY → vehicle_systems.model_assembler.VehicleDamageState.isCurrentModelUndamaged (Runtime property descriptor)
- vehicle_systems.model_assembler.VehicleDamageState — DECLARES_PROPERTY → vehicle_systems.model_assembler.VehicleDamageState.isSubmersionDeath (Runtime property descriptor)
- vehicle_systems.model_assembler.VehicleDamageState — DECLARES_PROPERTY → vehicle_systems.model_assembler.VehicleDamageState.modelState (Runtime property descriptor)
- vehicle_systems.model_assembler.VehicleDamageState — DECLARES_PROPERTY → vehicle_systems.model_assembler.VehicleDamageState.state (Runtime property descriptor)
- vehicle_systems.model_assembler.VehicleDamageState — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.model_assembler.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.model_assembler.range — DECLARES_METHOD → vehicle_systems.model_assembler.range._newrange__getitem_slice (Runtime class dictionary)
- vehicle_systems.model_assembler.range — DECLARES_METHOD → vehicle_systems.model_assembler.range.count (Runtime class dictionary)
- vehicle_systems.model_assembler.range — DECLARES_METHOD → vehicle_systems.model_assembler.range.index (Runtime class dictionary)
- vehicle_systems.model_assembler.range — DECLARES_PROPERTY → vehicle_systems.model_assembler.range.start (Runtime property descriptor)
- vehicle_systems.model_assembler.range — DECLARES_PROPERTY → vehicle_systems.model_assembler.range.step (Runtime property descriptor)
- vehicle_systems.model_assembler.range — DECLARES_PROPERTY → vehicle_systems.model_assembler.range.stop (Runtime property descriptor)
- vehicle_systems.model_assembler.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- vehicle_systems.model_assembler — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_systems.model_assembler — EXPOSES_RUNTIME_INSTANCE → items.components.shared_components.LodSettings (Instance found in module global namespace)
- vehicle_systems.model_assembler — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicle_systems.model_assembler — IMPORTS → CGF (Runtime module namespace reference)
- vehicle_systems.model_assembler — IMPORTS → GenericComponents (Runtime module namespace reference)
- vehicle_systems.model_assembler — IMPORTS → Math (Runtime module namespace reference)
- vehicle_systems.model_assembler — IMPORTS → Vehicular (Runtime module namespace reference)
- vehicle_systems.model_assembler — IMPORTS → WWISE (Runtime module namespace reference)
- vehicle_systems.model_assembler — IMPORTS → helpers.DecalMap (Runtime module namespace reference)
- vehicle_systems.model_assembler — IMPORTS → items.components.component_constants (Runtime module namespace reference)
- vehicle_systems.model_assembler — IMPORTS → items.components.shared_components (Runtime module namespace reference)
- vehicle_systems.model_assembler — IMPORTS → logging (Runtime module namespace reference)
- vehicle_systems.model_assembler — IMPORTS → material_kinds (Runtime module namespace reference)
- vehicle_systems.model_assembler — IMPORTS → math (Runtime module namespace reference)
- vehicle_systems.model_assembler — IMPORTS → math_utils (Runtime module namespace reference)
- vehicle_systems.model_assembler — IMPORTS → typing (Runtime module namespace reference)
- vehicle_systems.model_assembler — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:24Z | runtime_introspection | Read-only REPL inventory: 101 symbols and 64 relationships.
