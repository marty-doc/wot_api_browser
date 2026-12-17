# gui.shared.items_parameters.module_params runtime API

- Module: gui.shared.items_parameters.module_params
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:17Z
- Symbols: 138
- Resources: 0

## Runtime symbols

### gui.shared.items_parameters.module_params

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 71, 
  "attribute_names": [
    "AIMING_TIME_PROP_NAME", 
    "AUTOCANNON_SHOT_DISTANCE", 
    "AUTO_RELOAD_PROP_NAME", 
    "BURST_FIRE_RATE", 
    "ChassisParams", 
    "ChassisTypes", 
    "DAMAGE_PROP_NAME", 
    "DISPERSION_RADIUS_PROP_NAME", 
    "DUAL_ACCURACY_AFTER_SHOT_DISPERSION_ANGLE", 
    "DUAL_GUN_CHARGE_TIME", 
    "DUAL_GUN_RATE_TIME", 
    "EngineParams", 
    "GUARANTEED_STUN_DURATION_PROP_NAME", 
    "GUN_AUTO_RELOAD", 
    "GUN_AUTO_SHOOT", 
    "GUN_CAN_BE_AUTO_RELOAD", 
    "GUN_CAN_BE_AUTO_SHOOT", 
    "GUN_CAN_BE_DUAL_GUN", 
    "GUN_CAN_BE_TWIN_GUN", 
    "GUN_DUAL_GUN", 
    "GUN_TWIN_GUN", 
    "GunParams", 
    "IItemsCache", 
    "MAX_MUTABLE_DAMAGE_PROP_NAME", 
    "MIN_MUTABLE_DAMAGE_PROP_NAME", 
    "ONE_HUNDRED_PERCENTS", 
    "PIERCING_POWER_PROP_NAME", 
    "ParamsDictProxy", 
    "RELOAD_MAGAZINE_TIME_PROP_NAME", 
    "RELOAD_TIME_PROP_NAME", 
    "RELOAD_TIME_SECS_PROP_NAME", 
    "RadioParams", 
    "SHELLS_COUNT_PROP_NAME", 
    "SHELLS_PROP_NAME", 
    "SHELL_LOADING_TIME_PROP_NAME", 
    "SHELL_RELOADING_TIME_PROP_NAME", 
    "STUN_DURATION_PROP_NAME", 
    "TurretParams", 
    "VEHICLE_MODE", 
    "WeightedParam", 
    "absolute_import", 
    "calcGunParams", 
    "component_constants", 
    "decimal_round", 
    "dependency", 
    "division", 
    "formatCompatibles", 
    "g_paramsCache", 
    "getGunDescriptors", 
    "getHeatedAimingTime", 
    "getHeatedShotDispersion", 
    "getInstalledModuleVehicle", 
    "getLowChargeReloadTime", 
    "getLowChargeShotDispersion", 
    "getMaxSteeringLockAngle", 
    "getRocketAccelerationEnginePower", 
    "getShotsPerMinute", 
    "getTemperatureRateOfFire", 
    "getTurboshaftEnginePower", 
    "hasChassisMechanicBit", 
    "isDualAccuracy", 
    "isLowChargeShotGun", 
    "isOverheatedUnlimitedGun", 
    "isStunParamVisible", 
    "isTemperatureGun", 
    "isTwinGun", 
    "isUnlimitedClipGun", 
    "math", 
    "old_div", 
    "round_py2_style", 
    "round_py2_style_int"
  ]
}

### gui.shared.items_parameters.module_params.AIMING_TIME_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.module_params.AUTOCANNON_SHOT_DISTANCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.items_parameters.module_params.AUTO_RELOAD_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.module_params.BURST_FIRE_RATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.module_params.ChassisParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "chassisRepairTime", 
    "hasAutoSiege", 
    "isWheeled", 
    "isWheeledOnSpotRotation", 
    "itemsCache", 
    "maxSteeringLockAngle", 
    "rotationSpeed"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.WeightedParam"
  ]
}

### gui.shared.items_parameters.module_params.ChassisParams.chassisRepairTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.ChassisParams"
}

### gui.shared.items_parameters.module_params.ChassisParams.hasAutoSiege

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.ChassisParams"
}

### gui.shared.items_parameters.module_params.ChassisParams.isWheeled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.ChassisParams"
}

### gui.shared.items_parameters.module_params.ChassisParams.isWheeledOnSpotRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.ChassisParams"
}

### gui.shared.items_parameters.module_params.ChassisParams.maxSteeringLockAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.ChassisParams"
}

### gui.shared.items_parameters.module_params.ChassisParams.rotationSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.ChassisParams"
}

### gui.shared.items_parameters.module_params.ChassisTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AUTO_SIEGE", 
    "DEFAULT", 
    "ON_SPOT_ROTATION_WHEELED", 
    "WHEELED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.module_params.DAMAGE_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.module_params.DISPERSION_RADIUS_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.module_params.DUAL_ACCURACY_AFTER_SHOT_DISPERSION_ANGLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.module_params.DUAL_GUN_CHARGE_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.module_params.DUAL_GUN_RATE_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.module_params.EngineParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "enginePower", 
    "fireStartingChance", 
    "forwardMaxSpeed", 
    "rocketAccelerationEnginePower", 
    "turboshaftEnginePower"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.WeightedParam"
  ]
}

### gui.shared.items_parameters.module_params.EngineParams.enginePower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.EngineParams"
}

### gui.shared.items_parameters.module_params.EngineParams.fireStartingChance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.EngineParams"
}

### gui.shared.items_parameters.module_params.EngineParams.forwardMaxSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.EngineParams"
}

### gui.shared.items_parameters.module_params.EngineParams.rocketAccelerationEnginePower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.EngineParams"
}

### gui.shared.items_parameters.module_params.EngineParams.turboshaftEnginePower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.EngineParams"
}

### gui.shared.items_parameters.module_params.GUARANTEED_STUN_DURATION_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.module_params.GUN_AUTO_RELOAD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.items_parameters.module_params.GUN_AUTO_SHOOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.items_parameters.module_params.GUN_CAN_BE_AUTO_RELOAD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.items_parameters.module_params.GUN_CAN_BE_AUTO_SHOOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.items_parameters.module_params.GUN_CAN_BE_DUAL_GUN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.items_parameters.module_params.GUN_CAN_BE_TWIN_GUN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.items_parameters.module_params.GUN_DUAL_GUN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.items_parameters.module_params.GUN_TWIN_GUN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.items_parameters.module_params.GunParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_GUNS_WITH_HIDDEN_RELOAD_TIME", 
    "_GunParams__getVehicleGun", 
    "_GunParams__isSiegeModeDescr", 
    "_extractRawParams", 
    "_getCompatible", 
    "aimingTime", 
    "autoReloadTime", 
    "avgDamageList", 
    "avgDamagePerMinute", 
    "avgPiercingPower", 
    "burstCount", 
    "burstSize", 
    "burstTimeInterval", 
    "caliber", 
    "chargeTime", 
    "clipVehiclesCD", 
    "clipVehiclesCompatibles", 
    "compatibles", 
    "continuousDamagePerSecond", 
    "continuousShotsPerMinute", 
    "dispertionRadius", 
    "dualAccuracyAfterShotDispersionAngle", 
    "dualAccuracyCoolingDelay", 
    "getParamsDict", 
    "getReloadingType", 
    "maxAvgMutableDamageList", 
    "maxShotDistance", 
    "minAvgMutableDamageList", 
    "rateTime", 
    "reloadMagazineTime", 
    "reloadTime", 
    "reloadTimeSecs", 
    "reloadTimeSingleGun", 
    "reloadTimeTwinGun", 
    "shellLoadingTime", 
    "shellReloadingTime", 
    "shellsCompatibles", 
    "shellsCount", 
    "stunMaxDurationList", 
    "stunMinDurationList"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.WeightedParam"
  ]
}

### gui.shared.items_parameters.module_params.GunParams._GunParams__getVehicleGun

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.module_params.GunParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/module_params.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.GunParams._GunParams__isSiegeModeDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.module_params.GunParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/module_params.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.GunParams._extractRawParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.module_params.GunParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/module_params.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.GunParams._getCompatible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.module_params.GunParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/module_params.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.GunParams.aimingTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.autoReloadTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.avgDamageList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.avgDamagePerMinute

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.avgPiercingPower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.burstCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.burstSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.burstTimeInterval

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.caliber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.chargeTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.clipVehiclesCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.clipVehiclesCompatibles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.compatibles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.continuousDamagePerSecond

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.continuousShotsPerMinute

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.dispertionRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.dualAccuracyAfterShotDispersionAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.dualAccuracyCoolingDelay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.getParamsDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.module_params.GunParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/module_params.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.GunParams.getReloadingType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.module_params.GunParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/module_params.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.GunParams.maxAvgMutableDamageList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.maxShotDistance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.minAvgMutableDamageList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.rateTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.reloadMagazineTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.reloadTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.reloadTimeSecs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.reloadTimeSingleGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.reloadTimeTwinGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.shellLoadingTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.shellReloadingTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.shellsCompatibles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.shellsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.stunMaxDurationList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.GunParams.stunMinDurationList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

### gui.shared.items_parameters.module_params.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.items_parameters.module_params.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.IItemsCache"
}

### gui.shared.items_parameters.module_params.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.module_params.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.module_params.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.IItemsCache"
}

### gui.shared.items_parameters.module_params.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.module_params.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.module_params.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.IItemsCache"
}

### gui.shared.items_parameters.module_params.MAX_MUTABLE_DAMAGE_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.module_params.MIN_MUTABLE_DAMAGE_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.module_params.ONE_HUNDRED_PERCENTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.items_parameters.module_params.PIERCING_POWER_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.module_params.ParamsDictProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ParamsDictProxy__allAreLoaded", 
    "_ParamsDictProxy__cachedParams", 
    "_ParamsDictProxy__checkConditions", 
    "_ParamsDictProxy__conditions", 
    "_ParamsDictProxy__filteredByConditions", 
    "_ParamsDictProxy__loadAllValues", 
    "_ParamsDictProxy__paramsCalculator", 
    "_ParamsDictProxy__popped", 
    "get", 
    "items", 
    "iteritems", 
    "keys", 
    "pop", 
    "values"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.module_params.ParamsDictProxy._ParamsDictProxy__checkConditions

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.module_params.ParamsDictProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/base_params.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.ParamsDictProxy._ParamsDictProxy__loadAllValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.module_params.ParamsDictProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/base_params.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.ParamsDictProxy.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.module_params.ParamsDictProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "k", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/base_params.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.ParamsDictProxy.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.module_params.ParamsDictProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/base_params.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.ParamsDictProxy.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.module_params.ParamsDictProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/base_params.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.ParamsDictProxy.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.module_params.ParamsDictProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/base_params.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.ParamsDictProxy.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.module_params.ParamsDictProxy", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/base_params.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.ParamsDictProxy.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.module_params.ParamsDictProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/base_params.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.RELOAD_MAGAZINE_TIME_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.module_params.RELOAD_TIME_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.module_params.RELOAD_TIME_SECS_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.module_params.RadioParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "radioDistance"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.WeightedParam"
  ]
}

### gui.shared.items_parameters.module_params.RadioParams.radioDistance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.RadioParams"
}

### gui.shared.items_parameters.module_params.SHELLS_COUNT_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.module_params.SHELLS_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.module_params.SHELL_LOADING_TIME_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.module_params.SHELL_RELOADING_TIME_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.module_params.STUN_DURATION_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.module_params.TurretParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getCompatible", 
    "armor", 
    "circularVisionRadius", 
    "gunCompatibles", 
    "rotationSpeed"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.WeightedParam"
  ]
}

### gui.shared.items_parameters.module_params.TurretParams._getCompatible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.module_params.TurretParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/module_params.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.TurretParams.armor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.TurretParams"
}

### gui.shared.items_parameters.module_params.TurretParams.circularVisionRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.TurretParams"
}

### gui.shared.items_parameters.module_params.TurretParams.gunCompatibles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.TurretParams"
}

### gui.shared.items_parameters.module_params.TurretParams.rotationSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.TurretParams"
}

### gui.shared.items_parameters.module_params.VEHICLE_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DEFAULT", 
    "SIEGE"
  ], 
  "bases": []
}

### gui.shared.items_parameters.module_params.WeightedParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "weight"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.CompatibleParams"
  ]
}

### gui.shared.items_parameters.module_params.WeightedParam.weight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.WeightedParam"
}

### gui.shared.items_parameters.module_params.calcGunParams

- Kind: function
- Signature: (gunDescr, descriptors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "gunDescr", 
      "descriptors"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.decimal_round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "number", 
      "precision", 
      "rounding"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "ROUND_HALF_UP"
    ], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.formatCompatibles

- Kind: function
- Signature: (name, collection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "collection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/functions.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.getGunDescriptors

- Kind: function
- Signature: (gunDescr, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "gunDescr", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.getHeatedAimingTime

- Kind: function
- Signature: (aimingTime, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "aimingTime", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/params_utils.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.getHeatedShotDispersion

- Kind: function
- Signature: (shotDispersion, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "shotDispersion", 
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/params_utils.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.getInstalledModuleVehicle

- Kind: function
- Signature: (vehicleDescr, itemDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescr", 
      "itemDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/functions.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.getLowChargeReloadTime

- Kind: function
- Signature: (vehDescr, baseReloadSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehDescr", 
      "baseReloadSpeed"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/functions.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.getLowChargeShotDispersion

- Kind: function
- Signature: (vehDescr, originalShotDisp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehDescr", 
      "originalShotDisp"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/functions.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.getMaxSteeringLockAngle

- Kind: function
- Signature: (axleSteeringLockAngles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "axleSteeringLockAngles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/functions.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.getRocketAccelerationEnginePower

- Kind: function
- Signature: (vehicleDescr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescr", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/functions.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.getShotsPerMinute

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "descriptor", 
      "reloadTime", 
      "autoReloadGun"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.getTemperatureRateOfFire

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "descr", 
      "isVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/params_utils.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.getTurboshaftEnginePower

- Kind: function
- Signature: (vehicleDescr, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescr", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/functions.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.hasChassisMechanicBit

- Kind: function
- Signature: (mask, mechanic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "mask", 
      "mechanic"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/mechanic_detectors.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.isDualAccuracy

- Kind: function
- Signature: (gun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gun"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.isLowChargeShotGun

- Kind: function
- Signature: (descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.isOverheatedUnlimitedGun

- Kind: function
- Signature: (descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.isStunParamVisible

- Kind: function
- Signature: (shellDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "shellDict"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/functions.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.isTemperatureGun

- Kind: function
- Signature: (descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "descr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.isTwinGun

- Kind: function
- Signature: (gun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gun"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.isUnlimitedClipGun

- Kind: function
- Signature: (gun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gun"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.old_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/past/utils/__init__.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.round_py2_style

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.module_params.round_py2_style_int

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 53, 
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

- gui.shared.items_parameters.module_params.ChassisParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.ChassisParams.chassisRepairTime (Runtime property descriptor)
- gui.shared.items_parameters.module_params.ChassisParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.ChassisParams.hasAutoSiege (Runtime property descriptor)
- gui.shared.items_parameters.module_params.ChassisParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.ChassisParams.isWheeled (Runtime property descriptor)
- gui.shared.items_parameters.module_params.ChassisParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.ChassisParams.isWheeledOnSpotRotation (Runtime property descriptor)
- gui.shared.items_parameters.module_params.ChassisParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.ChassisParams.maxSteeringLockAngle (Runtime property descriptor)
- gui.shared.items_parameters.module_params.ChassisParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.ChassisParams.rotationSpeed (Runtime property descriptor)
- gui.shared.items_parameters.module_params.ChassisParams — INHERITS → gui.shared.items_parameters.base_params.WeightedParam (Runtime class __bases__)
- gui.shared.items_parameters.module_params.ChassisTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.module_params.EngineParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.EngineParams.enginePower (Runtime property descriptor)
- gui.shared.items_parameters.module_params.EngineParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.EngineParams.fireStartingChance (Runtime property descriptor)
- gui.shared.items_parameters.module_params.EngineParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.EngineParams.forwardMaxSpeed (Runtime property descriptor)
- gui.shared.items_parameters.module_params.EngineParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.EngineParams.rocketAccelerationEnginePower (Runtime property descriptor)
- gui.shared.items_parameters.module_params.EngineParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.EngineParams.turboshaftEnginePower (Runtime property descriptor)
- gui.shared.items_parameters.module_params.EngineParams — INHERITS → gui.shared.items_parameters.base_params.WeightedParam (Runtime class __bases__)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_METHOD → gui.shared.items_parameters.module_params.GunParams._GunParams__getVehicleGun (Runtime class dictionary)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_METHOD → gui.shared.items_parameters.module_params.GunParams._GunParams__isSiegeModeDescr (Runtime class dictionary)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_METHOD → gui.shared.items_parameters.module_params.GunParams._extractRawParams (Runtime class dictionary)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_METHOD → gui.shared.items_parameters.module_params.GunParams._getCompatible (Runtime class dictionary)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_METHOD → gui.shared.items_parameters.module_params.GunParams.getParamsDict (Runtime class dictionary)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_METHOD → gui.shared.items_parameters.module_params.GunParams.getReloadingType (Runtime class dictionary)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.aimingTime (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.autoReloadTime (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.avgDamageList (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.avgDamagePerMinute (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.avgPiercingPower (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.burstCount (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.burstSize (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.burstTimeInterval (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.caliber (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.chargeTime (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.clipVehiclesCD (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.clipVehiclesCompatibles (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.compatibles (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.continuousDamagePerSecond (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.continuousShotsPerMinute (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.dispertionRadius (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.dualAccuracyAfterShotDispersionAngle (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.dualAccuracyCoolingDelay (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.maxAvgMutableDamageList (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.maxShotDistance (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.minAvgMutableDamageList (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.rateTime (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.reloadMagazineTime (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.reloadTime (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.reloadTimeSecs (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.reloadTimeSingleGun (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.reloadTimeTwinGun (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.shellLoadingTime (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.shellReloadingTime (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.shellsCompatibles (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.shellsCount (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.stunMaxDurationList (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.GunParams.stunMinDurationList (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams — INHERITS → gui.shared.items_parameters.base_params.WeightedParam (Runtime class __bases__)
- gui.shared.items_parameters.module_params.IItemsCache — DECLARES_METHOD → gui.shared.items_parameters.module_params.IItemsCache.fini (Runtime class dictionary)
- gui.shared.items_parameters.module_params.IItemsCache — DECLARES_METHOD → gui.shared.items_parameters.module_params.IItemsCache.init (Runtime class dictionary)
- gui.shared.items_parameters.module_params.IItemsCache — DECLARES_METHOD → gui.shared.items_parameters.module_params.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.items_parameters.module_params.IItemsCache — DECLARES_METHOD → gui.shared.items_parameters.module_params.IItemsCache.update (Runtime class dictionary)
- gui.shared.items_parameters.module_params.IItemsCache — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.items_parameters.module_params.IItemsCache — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.IItemsCache.items (Runtime property descriptor)
- gui.shared.items_parameters.module_params.IItemsCache — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.items_parameters.module_params.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.items_parameters.module_params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.module_params.ParamsDictProxy._ParamsDictProxy__checkConditions (Runtime class dictionary)
- gui.shared.items_parameters.module_params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.module_params.ParamsDictProxy._ParamsDictProxy__loadAllValues (Runtime class dictionary)
- gui.shared.items_parameters.module_params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.module_params.ParamsDictProxy.get (Runtime class dictionary)
- gui.shared.items_parameters.module_params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.module_params.ParamsDictProxy.items (Runtime class dictionary)
- gui.shared.items_parameters.module_params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.module_params.ParamsDictProxy.iteritems (Runtime class dictionary)
- gui.shared.items_parameters.module_params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.module_params.ParamsDictProxy.keys (Runtime class dictionary)
- gui.shared.items_parameters.module_params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.module_params.ParamsDictProxy.pop (Runtime class dictionary)
- gui.shared.items_parameters.module_params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.module_params.ParamsDictProxy.values (Runtime class dictionary)
- gui.shared.items_parameters.module_params.ParamsDictProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.module_params.RadioParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.RadioParams.radioDistance (Runtime property descriptor)
- gui.shared.items_parameters.module_params.RadioParams — INHERITS → gui.shared.items_parameters.base_params.WeightedParam (Runtime class __bases__)
- gui.shared.items_parameters.module_params.TurretParams — DECLARES_METHOD → gui.shared.items_parameters.module_params.TurretParams._getCompatible (Runtime class dictionary)
- gui.shared.items_parameters.module_params.TurretParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.TurretParams.armor (Runtime property descriptor)
- gui.shared.items_parameters.module_params.TurretParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.TurretParams.circularVisionRadius (Runtime property descriptor)
- gui.shared.items_parameters.module_params.TurretParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.TurretParams.gunCompatibles (Runtime property descriptor)
- gui.shared.items_parameters.module_params.TurretParams — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.TurretParams.rotationSpeed (Runtime property descriptor)
- gui.shared.items_parameters.module_params.TurretParams — INHERITS → gui.shared.items_parameters.base_params.WeightedParam (Runtime class __bases__)
- gui.shared.items_parameters.module_params.WeightedParam — DECLARES_PROPERTY → gui.shared.items_parameters.module_params.WeightedParam.weight (Runtime property descriptor)
- gui.shared.items_parameters.module_params.WeightedParam — INHERITS → gui.shared.items_parameters.base_params.CompatibleParams (Runtime class __bases__)
- gui.shared.items_parameters.module_params — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.items_parameters.module_params — IMPORTS → items.components.component_constants (Runtime module namespace reference)
- gui.shared.items_parameters.module_params — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:17Z | runtime_introspection | Read-only REPL inventory: 138 symbols and 84 relationships.
