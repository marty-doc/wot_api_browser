# physics_shared runtime API

- Module: physics_shared
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:18Z
- Symbols: 233
- Resources: 0

## Runtime symbols

### physics_shared

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 150, 
  "attribute_names": [
    "ALLOWED_PENETRATION", 
    "ANCHOR_CONST_FRACTION", 
    "ANCHOR_MAX_REACTION_FACTOR", 
    "ANCHOR_VEL_FACTOR", 
    "ARENA_BOUNDS_FRICTION_HOR", 
    "ARENA_BOUNDS_FRICTION_VERT", 
    "Any", 
    "BODY_HEIGHT", 
    "BigWorld", 
    "CLEARANCE", 
    "CLEARANCE_MAX", 
    "CLEARANCE_MIN", 
    "CLEARANCE_RATIO_LONG", 
    "CLEARANCE_TO_LENGTH_MAX", 
    "CLEARANCE_TO_LENGTH_MIN", 
    "CMY_MAX", 
    "CMY_MID", 
    "CMY_MIN", 
    "CONTACT_ENERGY_POW", 
    "CONTACT_ENERGY_POW2", 
    "CONTACT_FRICTION_DESTRUCTIBLES", 
    "CONTACT_FRICTION_EXTRA", 
    "CONTACT_FRICTION_STATICS", 
    "CONTACT_FRICTION_TERRAIN", 
    "CONTACT_FRICTION_VEHICLES", 
    "CONTACT_PENETRATION", 
    "DYN_RATIO_MAX", 
    "DYN_RATIO_MID", 
    "DYN_RATIO_MIN", 
    "ENGINE_RADIUS", 
    "FREEZE_ACCEL_EPSILON", 
    "FREEZE_ANG_ACCEL_EPSILON", 
    "FREEZE_ANG_VEL_EPSILON", 
    "FREEZE_VEL_EPSILON", 
    "FRICTION_RATIO", 
    "G", 
    "GRAVITY_FACTOR", 
    "GRAVITY_FACTOR_SCALED", 
    "HALF_SERVER_TICK", 
    "HARD_RATIO_MAX", 
    "HARD_RATIO_MIN", 
    "IS_CLIENT", 
    "IS_EDITOR", 
    "KMH_TO_MS", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "MID_SOLVING_ITERATIONS", 
    "Math", 
    "NUM_ITERATIONS", 
    "NUM_ITERATIONS_ACCURATE", 
    "NUM_SPRINGS_LONG", 
    "NUM_SPRINGS_NORMAL", 
    "NUM_SUBSTEPS", 
    "NUM_SUBSTEPS_IN_DETAILED_MODE", 
    "NUM_SUBSTEPS_IN_STANDARD_MODE", 
    "PHYSICAL_INF", 
    "RESTITUTION", 
    "ROLLER_CONTACT_IGNORE_ANGLE", 
    "ROLLER_FRICTION_ANGLE_MAX", 
    "ROLLER_FRICTION_ANGLE_MIN", 
    "ROLLER_FRICTION_GAIN_MAX", 
    "ROLLER_FRICTION_GAIN_MIN", 
    "ROLLER_HORIZONTAL_SURFACE_ANGLE", 
    "ROLLER_REACTION_COEFF_FOR_STATIC", 
    "SERVER_TICK_LENGTH", 
    "SHOT_PREDICTION_BUFFER", 
    "SIDE_MOVEMENT_THRESHOLD", 
    "SLOPE_FRICTION_FUNC_DEF", 
    "SLOPE_FRICTION_FUNC_VAL", 
    "SLOPE_FRICTION_MODELS_FUNC_VAL", 
    "SUSP_COMPRESSION_MAX", 
    "SUSP_COMPRESSION_MAX_MASS", 
    "SUSP_COMPRESSION_MIN", 
    "SUSP_COMPRESSION_MIN_MASS", 
    "TRACKS_PENETRATION", 
    "TRACK_LENGTH_MAX", 
    "TRACK_LENGTH_MIN", 
    "TRACK_SCROLL_LIMITS", 
    "USE_PSEUDO_CONTACTS", 
    "USE_SSE_SOLVER_IN_DETAILED_MODE", 
    "USE_SSE_SOLVER_IN_STANDARD_MODE", 
    "VEHICLE_ON_BODY_DEFAULT_FRICTION", 
    "VEHICLE_ON_OBSTACLE_COLLISION_BOX_MIN_HEIGHT", 
    "VEHICLE_PHYSICS_TYPE", 
    "VehicleDescrType", 
    "VehicleDescriptor", 
    "WARMSTARTING_THRESHOLD", 
    "WARMSTARTING_VEHICLE_STATICS", 
    "WARMSTARTING_VEHICLE_VEHICLE", 
    "WEIGHT_SCALE", 
    "WIDTH_LONG", 
    "WIDTH_VERY_LONG", 
    "ZERO_VECTOR3", 
    "_ABSOLUTE_SPEED_LIMIT", 
    "_ALLOWER_RPM_EXCESS_UNBOUNDED", 
    "_DEFAULT_FAKE_GEARBOX_SETTINGS", 
    "_LOG_INIT_PARAMS", 
    "_SIMULATION_Y_BOUND", 
    "_clamp", 
    "_computeCenterOfMassShift", 
    "_computeHardRatio", 
    "_computeSuspCompression", 
    "_computeTrackLength", 
    "_cosDeg", 
    "_powerCurve", 
    "_sinDeg", 
    "absolute_import", 
    "applyRotationAndPowerFactors", 
    "applyVehDescrMiscFactors", 
    "collections", 
    "computeBarrelLocalPoint", 
    "configureModelShapePhysics", 
    "configurePhysics", 
    "configurePhysicsMode", 
    "copy", 
    "decodeRestrictedValueFromUint", 
    "decodeTrackScrolling", 
    "division", 
    "encodeRestrictedValueToUint", 
    "encodeTrackScrolling", 
    "g_confUpdaters", 
    "getAppliedGravityMultiplier", 
    "getDeafultVehicleModelXPhysicsCfg", 
    "getDefaultChassisXPhysicsCfg", 
    "getDefaultTankVehicleXPhysicsShapeCfg", 
    "getDefaultTankXPhysicsCfg", 
    "getDefaultVehicleXPhysicsCfg", 
    "getDefaultVehicleXPhysicsShapeCfg", 
    "getDefaultWheeledChassisXPhysicsCfg", 
    "getDefaultWheeledTechXPhysicsCfg", 
    "getDefaultWheeledVehicleModelXPhysicsCfg", 
    "getDefaultWheeledVehicleXPhysicsShapeCfg", 
    "getShootTimeCorrection", 
    "getShotPredictionWindow", 
    "init", 
    "initVehiclePhysicsClient", 
    "initVehiclePhysicsEditor", 
    "initVehiclePhysicsForced", 
    "initVehiclePhysicsServer", 
    "linearInterpolate", 
    "math", 
    "setTrackBitToBitMask", 
    "updateCommonConf", 
    "updateConf", 
    "updatePhysics", 
    "updatePhysicsCfg", 
    "vehicles", 
    "viewitems", 
    "xrange"
  ]
}

### physics_shared.ALLOWED_PENETRATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.ANCHOR_CONST_FRACTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.ANCHOR_MAX_REACTION_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.ANCHOR_VEL_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.ARENA_BOUNDS_FRICTION_HOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.ARENA_BOUNDS_FRICTION_VERT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.BODY_HEIGHT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.CLEARANCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.CLEARANCE_MAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.CLEARANCE_MIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.CLEARANCE_RATIO_LONG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.CLEARANCE_TO_LENGTH_MAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.CLEARANCE_TO_LENGTH_MIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.CMY_MAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.CMY_MID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.CMY_MIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.CONTACT_ENERGY_POW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.CONTACT_ENERGY_POW2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.CONTACT_FRICTION_DESTRUCTIBLES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.CONTACT_FRICTION_EXTRA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.CONTACT_FRICTION_STATICS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.CONTACT_FRICTION_TERRAIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.CONTACT_FRICTION_VEHICLES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.CONTACT_PENETRATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.DYN_RATIO_MAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.DYN_RATIO_MID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.DYN_RATIO_MIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.ENGINE_RADIUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.FREEZE_ACCEL_EPSILON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.FREEZE_ANG_ACCEL_EPSILON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.FREEZE_ANG_VEL_EPSILON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.FREEZE_VEL_EPSILON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.FRICTION_RATIO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.G

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.GRAVITY_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.GRAVITY_FACTOR_SCALED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.HALF_SERVER_TICK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.HARD_RATIO_MAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.HARD_RATIO_MIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### physics_shared.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### physics_shared.KMH_TO_MS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.LOG_CURRENT_EXCEPTION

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

### physics_shared.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### physics_shared.LOG_ERROR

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

### physics_shared.MID_SOLVING_ITERATIONS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### physics_shared.NUM_ITERATIONS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### physics_shared.NUM_ITERATIONS_ACCURATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### physics_shared.NUM_SPRINGS_LONG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### physics_shared.NUM_SPRINGS_NORMAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### physics_shared.NUM_SUBSTEPS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### physics_shared.NUM_SUBSTEPS_IN_DETAILED_MODE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### physics_shared.NUM_SUBSTEPS_IN_STANDARD_MODE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### physics_shared.PHYSICAL_INF

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### physics_shared.RESTITUTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.ROLLER_CONTACT_IGNORE_ANGLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### physics_shared.ROLLER_FRICTION_ANGLE_MAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.ROLLER_FRICTION_ANGLE_MIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.ROLLER_FRICTION_GAIN_MAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.ROLLER_FRICTION_GAIN_MIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.ROLLER_HORIZONTAL_SURFACE_ANGLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### physics_shared.ROLLER_REACTION_COEFF_FOR_STATIC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.SERVER_TICK_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.SHOT_PREDICTION_BUFFER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.SIDE_MOVEMENT_THRESHOLD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.SUSP_COMPRESSION_MAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.SUSP_COMPRESSION_MAX_MASS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.SUSP_COMPRESSION_MIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.SUSP_COMPRESSION_MIN_MASS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.TRACKS_PENETRATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.TRACK_LENGTH_MAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.TRACK_LENGTH_MIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.USE_PSEUDO_CONTACTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### physics_shared.USE_SSE_SOLVER_IN_DETAILED_MODE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### physics_shared.USE_SSE_SOLVER_IN_STANDARD_MODE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### physics_shared.VEHICLE_ON_BODY_DEFAULT_FRICTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.VEHICLE_ON_OBSTACLE_COLLISION_BOX_MIN_HEIGHT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.VEHICLE_PHYSICS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "TANK", 
    "WHEELED_TECH"
  ], 
  "bases": []
}

### physics_shared.VehicleDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 138, 
  "attribute_names": [
    "_VehicleDescriptor__activeGunShotIdx", 
    "_VehicleDescriptor__activeGunShotPosition", 
    "_VehicleDescriptor__activeTurretPos", 
    "_VehicleDescriptor__applyExternalData", 
    "_VehicleDescriptor__boundingRadius", 
    "_VehicleDescriptor__checkCompatibilityWithOptDevices", 
    "_VehicleDescriptor__computeWeight", 
    "_VehicleDescriptor__getChassisEffectNames", 
    "_VehicleDescriptor__getExtDataValue", 
    "_VehicleDescriptor__getIsHullAimingAvailable", 
    "_VehicleDescriptor__get_boundingRadius", 
    "_VehicleDescriptor__initFromCompactDescr", 
    "_VehicleDescriptor__installGun", 
    "_VehicleDescriptor__recoveryOriginalComponents", 
    "_VehicleDescriptor__selectBestHull", 
    "_VehicleDescriptor__selectTurretForGun", 
    "_VehicleDescriptor__setHullAndCall", 
    "_VehicleDescriptor__set_activeGunShotIndex", 
    "_VehicleDescriptor__set_activeGunShotPosition", 
    "_VehicleDescriptor__set_activeTurretPos", 
    "_VehicleDescriptor__updateAttributes", 
    "_customRoleSlotTypeId", 
    "_defaultMaxHealth", 
    "_maxHealth", 
    "_modifications", 
    "_optDevSlotsMap", 
    "_rebuildOptDevSlotsMap", 
    "_updateSupplySlots", 
    "activeGunShotIndex", 
    "activeGunShotPosition", 
    "activeTurretPosition", 
    "applyDescrModifyAttrs", 
    "applyModificationsAttrs", 
    "applyOptDevFactorsForAspect", 
    "applyOptionalDevicesMiscAttrs", 
    "battleModifiers", 
    "boundingRadius", 
    "camouflages", 
    "chassis", 
    "chassisCfg", 
    "clipReloadExtraName", 
    "computeBaseInvisibility", 
    "customRoleSlotTypeId", 
    "defaultMaxHealth", 
    "descrModifyAttrsApplied", 
    "engine", 
    "enhancements", 
    "extras", 
    "extrasDict", 
    "fuelTank", 
    "getComponentsByType", 
    "getCost", 
    "getDevices", 
    "getHitTesterManagers", 
    "getMaxRepairCost", 
    "getModificationsFilter", 
    "getOptDevSupplySlot", 
    "getPostProgressionDynAttrs", 
    "getPostProgressionModifications", 
    "getShot", 
    "getSlotPrefabs", 
    "gun", 
    "gunInstallations", 
    "gunReloadExtraName", 
    "hasAutoSiegeMode", 
    "hasBurnout", 
    "hasBurst", 
    "hasCharge", 
    "hasDualAccuracy", 
    "hasHydraulicChassis", 
    "hasRocketAcceleration", 
    "hasSiegeMode", 
    "hasSpeedometer", 
    "hasStagedJetBoosters", 
    "hasTag", 
    "hasTurboshaftEngine", 
    "hasWheeledDash", 
    "hull", 
    "installComponent", 
    "installCustomRoleSlot", 
    "installEnhancements", 
    "installModifications", 
    "installOptDevsSequence", 
    "installOptionalDevice", 
    "installTurret", 
    "isAutoShootGunVehicle", 
    "isDualgunVehicle", 
    "isHullAimingAvailable", 
    "isPitchHullAimingAvailable", 
    "isTrackWithinTrack", 
    "isTwinGunVehicle", 
    "isUnlimitedClipVehicle", 
    "isWheeledOnMoveRotation", 
    "isWheeledOnSpotRotation", 
    "isWheeledVehicle", 
    "isYawHullAimingAvailable", 
    "iterOptDevsWithSlots", 
    "keepPrereqs", 
    "level", 
    "makeCompactDescr", 
    "maxHealth", 
    "maxHullAimingPitch", 
    "mayInstallComponent", 
    "mayInstallOptDevsSequence", 
    "mayInstallOptionalDevice", 
    "mayInstallTurret", 
    "maySwapOptionalDevice", 
    "mechanicsParams", 
    "minHullAimingPitch", 
    "miscAttrs", 
    "modifications", 
    "name", 
    "objectSlots", 
    "observerPosOnChassis", 
    "observerPosOnTurret", 
    "onSiegeStateChanged", 
    "optionalDevices", 
    "physics", 
    "playerEmblems", 
    "playerInscriptions", 
    "prerequisites", 
    "radio", 
    "rebuildAttrs", 
    "removeOptionalDevice", 
    "role", 
    "rollingFriction", 
    "setCamouflage", 
    "setPlayerEmblem", 
    "setPlayerInscription", 
    "shootExtraName", 
    "shot", 
    "supplySlots", 
    "swapOptionalDevice", 
    "turret", 
    "turrets", 
    "type", 
    "visibilityCheckPoints", 
    "xphysics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### physics_shared.VehicleDescriptor._VehicleDescriptor__applyExternalData

- Kind: method
- Signature: (self, extData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices

- Kind: method
- Signature: (self, optDevicesLayouts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevicesLayouts"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor._VehicleDescriptor__computeWeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames

- Kind: method
- Signature: (self, effectGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effectGroup"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor._VehicleDescriptor__getExtDataValue

- Kind: method
- Signature: (self, extData, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "extData", 
      "key"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2806, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor._VehicleDescriptor__get_boundingRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "vehMode", 
      "vehType"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor._VehicleDescriptor__installGun

- Kind: method
- Signature: (self, gunID, turretPositionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gunID", 
      "turretPositionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor._VehicleDescriptor__selectBestHull

- Kind: method
- Signature: (self, turrets, chassis)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "turrets", 
      "chassis"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor._VehicleDescriptor__selectTurretForGun

- Kind: method
- Signature: (self, gunID, turretPositionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gunID", 
      "turretPositionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor._VehicleDescriptor__setHullAndCall

- Kind: method
- Signature: (self, hullDescr, callable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hullDescr", 
      "callable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex

- Kind: method
- Signature: (self, shotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition

- Kind: method
- Signature: (self, gunShotPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunShotPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos

- Kind: method
- Signature: (self, turretPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "turretPosition"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor._VehicleDescriptor__updateAttributes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onAnyApp", 
      "updateDescrAttrs"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor._rebuildOptDevSlotsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1725, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor._updateSupplySlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.activeGunShotIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.activeGunShotPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.activeTurretPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.applyDescrModifyAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.applyModificationsAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.applyOptDevFactorsForAspect

- Kind: method
- Signature: (self, factors, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "factors", 
      "aspect"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.applyOptionalDevicesMiscAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.boundingRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.chassisCfg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.clipReloadExtraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.computeBaseInvisibility

- Kind: method
- Signature: (self, crewFactor, camouflageId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "crewFactor", 
      "camouflageId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.customRoleSlotTypeId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.defaultMaxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.getComponentsByType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeName", 
      "positionIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.getCost

- Kind: method
- Signature: (self, itemPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemPrices"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1877, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.getDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.getHitTesterManagers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.getMaxRepairCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1924, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.getModificationsFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.getOptDevSupplySlot

- Kind: method
- Signature: (self, optDevCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevCompDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.getPostProgressionDynAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.getPostProgressionModifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.getShot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.getSlotPrefabs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "outfit", 
      "styleName"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.gunReloadExtraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.hasAutoSiegeMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.hasBurnout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.hasBurst

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.hasCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.hasDualAccuracy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.hasHydraulicChassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.hasRocketAcceleration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.hasSiegeMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.hasSpeedometer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.hasStagedJetBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.hasTag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.hasTurboshaftEngine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.hasWheeledDash

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.installComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "positionIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.installCustomRoleSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "customRoleSlotTypeId", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.installEnhancements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enhancements", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.installModifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "modificationIDs", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.installOptDevsSequence

- Kind: method
- Signature: (self, optDevSequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevSequence"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.installOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "slotIdx", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.installTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "turretCompactDescr", 
      "gunCompactDescr", 
      "positionIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.isAutoShootGunVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.isDualgunVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.isHullAimingAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.isPitchHullAimingAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.isTwinGunVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.isUnlimitedClipVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.isWheeledOnMoveRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.isWheeledOnSpotRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.isWheeledVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.isYawHullAimingAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.iterOptDevsWithSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1717, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.keepPrereqs

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.makeCompactDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.maxHullAimingPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.mayInstallComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "positionIndex", 
      "optDevicesLayouts"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.mayInstallOptDevsSequence

- Kind: method
- Signature: (self, optDevSequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevSequence"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.mayInstallOptionalDevice

- Kind: method
- Signature: (self, compactDescr, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.mayInstallTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "turretCompactDescr", 
      "gunCompactDescr", 
      "positionIndex", 
      "optDevicesLayouts"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.maySwapOptionalDevice

- Kind: method
- Signature: (self, leftID, rightID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftID", 
      "rightID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.minHullAimingPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.modifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.objectSlots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.onSiegeStateChanged

- Kind: method
- Signature: (self, siegeMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "siegeMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.prerequisites

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newPhysic", 
      "styleName"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "True", 
      ""
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.rebuildAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.removeOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotIdx", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.rollingFriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.setCamouflage

- Kind: method
- Signature: (self, position, camouflageID, startTime, durationDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "position", 
      "camouflageID", 
      "startTime", 
      "durationDays"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.setPlayerEmblem

- Kind: method
- Signature: (self, position, emblemID, startTime, durationDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "position", 
      "emblemID", 
      "startTime", 
      "durationDays"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.setPlayerInscription

- Kind: method
- Signature: (self, position, inscriptionID, startTime, durationDays, color)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "position", 
      "inscriptionID", 
      "startTime", 
      "durationDays", 
      "color"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.VehicleDescriptor.shootExtraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

### physics_shared.VehicleDescriptor.swapOptionalDevice

- Kind: method
- Signature: (self, leftID, rightID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "physics_shared.VehicleDescriptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftID", 
      "rightID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 1703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.WARMSTARTING_THRESHOLD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.WARMSTARTING_VEHICLE_STATICS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### physics_shared.WARMSTARTING_VEHICLE_VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### physics_shared.WEIGHT_SCALE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.WIDTH_LONG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared.WIDTH_VERY_LONG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared._ABSOLUTE_SPEED_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### physics_shared._ALLOWER_RPM_EXCESS_UNBOUNDED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared._LOG_INIT_PARAMS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### physics_shared._SIMULATION_Y_BOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### physics_shared._clamp

- Kind: function
- Signature: (minBound, arg, maxBound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "minBound", 
      "arg", 
      "maxBound"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 1227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared._computeCenterOfMassShift

- Kind: function
- Signature: (mass, enginePower)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "mass", 
      "enginePower"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 1158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared._computeHardRatio

- Kind: function
- Signature: (clearance, length)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "clearance", 
      "length"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 1198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared._computeSuspCompression

- Kind: function
- Signature: (mass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "mass"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 1173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared._computeTrackLength

- Kind: function
- Signature: (clearance, length)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "clearance", 
      "length"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 1185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared._cosDeg

- Kind: function
- Signature: (angle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "angle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared._powerCurve

- Kind: function
- Signature: (arg, argMin, argMid, argMax, valMin, valMid, valMax)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "arg", 
      "argMin", 
      "argMid", 
      "argMax", 
      "valMin", 
      "valMid", 
      "valMax"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared._sinDeg

- Kind: function
- Signature: (angle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "angle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.applyRotationAndPowerFactors

- Kind: function
- Signature: (cfg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cfg"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 952, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.applyVehDescrMiscFactors

- Kind: function
- Signature: (typeDescr, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "typeDescr", 
      "mode"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.computeBarrelLocalPoint

- Kind: function
- Signature: (vehDescr, turretYaw, gunPitch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehDescr", 
      "turretYaw", 
      "gunPitch"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 1133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.configureModelShapePhysics

- Kind: function
- Signature: (cfg, typeDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cfg", 
      "typeDesc"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.configurePhysics

- Kind: function
- Signature: (physics, baseCfg, typeDescr, gravityFactor, updateSiegeModeFromCfg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "physics", 
      "baseCfg", 
      "typeDescr", 
      "gravityFactor", 
      "updateSiegeModeFromCfg"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.configurePhysicsMode

- Kind: function
- Signature: (cfg, typeDesc, gravityFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cfg", 
      "typeDesc", 
      "gravityFactor"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.decodeRestrictedValueFromUint

- Kind: function
- Signature: (code, bits, minBound, maxBound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "code", 
      "bits", 
      "minBound", 
      "maxBound"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/gun_rotation_shared.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.decodeTrackScrolling

- Kind: function
- Signature: (code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "code"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 1244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.encodeRestrictedValueToUint

- Kind: function
- Signature: (angle, bits, minBound, maxBound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "angle", 
      "bits", 
      "minBound", 
      "maxBound"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/gun_rotation_shared.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.encodeTrackScrolling

- Kind: function
- Signature: (leftScroll, rightScroll)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "leftScroll", 
      "rightScroll"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 1237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.getAppliedGravityMultiplier

- Kind: function
- Signature: (physics, typeDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "physics", 
      "typeDesc"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.getDeafultVehicleModelXPhysicsCfg

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.getDefaultChassisXPhysicsCfg

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.getDefaultTankVehicleXPhysicsShapeCfg

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.getDefaultTankXPhysicsCfg

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.getDefaultVehicleXPhysicsCfg

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.getDefaultVehicleXPhysicsShapeCfg

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.getDefaultWheeledChassisXPhysicsCfg

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.getDefaultWheeledTechXPhysicsCfg

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.getDefaultWheeledVehicleModelXPhysicsCfg

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.getDefaultWheeledVehicleXPhysicsShapeCfg

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.getShootTimeCorrection

- Kind: function
- Signature: (roundTripTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "roundTripTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 1285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.getShotPredictionWindow

- Kind: function
- Signature: (roundTripTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "roundTripTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 1291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.initVehiclePhysicsClient

- Kind: function
- Signature: (physics, typeDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "physics", 
      "typeDesc"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.initVehiclePhysicsEditor

- Kind: function
- Signature: (physics, typeDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "physics", 
      "typeDesc"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 992, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.initVehiclePhysicsForced

- Kind: function
- Signature: (physics, typeDesc, forcedCfg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "physics", 
      "typeDesc", 
      "forcedCfg"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.initVehiclePhysicsServer

- Kind: function
- Signature: (physics, typeDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "physics", 
      "typeDesc"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.linearInterpolate

- Kind: function
- Signature: (arg, argMin, argMax, valMin, valMax)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "arg", 
      "argMin", 
      "argMax", 
      "valMin", 
      "valMax"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 1146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.setTrackBitToBitMask

- Kind: function
- Signature: (bitMask, trackPairIdx, isLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "bitMask", 
      "trackPairIdx", 
      "isLeft"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 1311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.updateCommonConf

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.updateConf

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.updatePhysics

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "physics", 
      "typeDesc", 
      "isSoftUpdate", 
      "gravityMultiplier"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "1.0"
    ], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 734, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.updatePhysicsCfg

- Kind: function
- Signature: (baseCfg, typeDesc, cfg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "baseCfg", 
      "typeDesc", 
      "cfg"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/physics_shared.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### physics_shared.viewitems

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

### physics_shared.xrange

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

- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor._VehicleDescriptor__applyExternalData (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor._VehicleDescriptor__computeWeight (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor._VehicleDescriptor__getExtDataValue (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor._VehicleDescriptor__get_boundingRadius (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor._VehicleDescriptor__installGun (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor._VehicleDescriptor__selectBestHull (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor._VehicleDescriptor__selectTurretForGun (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor._VehicleDescriptor__setHullAndCall (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor._VehicleDescriptor__updateAttributes (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor._rebuildOptDevSlotsMap (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor._updateSupplySlots (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.applyDescrModifyAttrs (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.applyModificationsAttrs (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.applyOptDevFactorsForAspect (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.applyOptionalDevicesMiscAttrs (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.computeBaseInvisibility (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.getComponentsByType (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.getCost (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.getDevices (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.getHitTesterManagers (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.getMaxRepairCost (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.getModificationsFilter (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.getOptDevSupplySlot (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.getPostProgressionDynAttrs (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.getPostProgressionModifications (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.getShot (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.getSlotPrefabs (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.hasTag (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.installComponent (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.installCustomRoleSlot (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.installEnhancements (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.installModifications (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.installOptDevsSequence (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.installOptionalDevice (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.installTurret (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.iterOptDevsWithSlots (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.keepPrereqs (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.makeCompactDescr (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.mayInstallComponent (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.mayInstallOptDevsSequence (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.mayInstallOptionalDevice (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.mayInstallTurret (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.maySwapOptionalDevice (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.onSiegeStateChanged (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.prerequisites (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.rebuildAttrs (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.removeOptionalDevice (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.setCamouflage (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.setPlayerEmblem (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.setPlayerInscription (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_METHOD → physics_shared.VehicleDescriptor.swapOptionalDevice (Runtime class dictionary)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.activeGunShotIndex (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.activeGunShotPosition (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.activeTurretPosition (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.boundingRadius (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.chassisCfg (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.clipReloadExtraName (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.customRoleSlotTypeId (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.defaultMaxHealth (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.gunReloadExtraName (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.hasAutoSiegeMode (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.hasBurnout (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.hasBurst (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.hasCharge (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.hasDualAccuracy (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.hasHydraulicChassis (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.hasRocketAcceleration (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.hasSiegeMode (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.hasSpeedometer (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.hasStagedJetBoosters (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.hasTurboshaftEngine (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.hasWheeledDash (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.isAutoShootGunVehicle (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.isDualgunVehicle (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.isHullAimingAvailable (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.isPitchHullAimingAvailable (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.isTrackWithinTrack (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.isTwinGunVehicle (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.isUnlimitedClipVehicle (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.isWheeledOnMoveRotation (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.isWheeledOnSpotRotation (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.isWheeledVehicle (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.isYawHullAimingAvailable (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.maxHealth (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.maxHullAimingPitch (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.minHullAimingPitch (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.modifications (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.objectSlots (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.role (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.rollingFriction (Runtime property descriptor)
- physics_shared.VehicleDescriptor — DECLARES_PROPERTY → physics_shared.VehicleDescriptor.shootExtraName (Runtime property descriptor)
- physics_shared.VehicleDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- physics_shared.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- physics_shared — IMPORTS → BigWorld (Runtime module namespace reference)
- physics_shared — IMPORTS → Math (Runtime module namespace reference)
- physics_shared — IMPORTS → collections (Runtime module namespace reference)
- physics_shared — IMPORTS → copy (Runtime module namespace reference)
- physics_shared — IMPORTS → items.vehicles (Runtime module namespace reference)
- physics_shared — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:18Z | runtime_introspection | Read-only REPL inventory: 233 symbols and 107 relationships.
