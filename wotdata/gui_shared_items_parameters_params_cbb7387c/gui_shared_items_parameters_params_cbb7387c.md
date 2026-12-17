# gui.shared.items_parameters.params runtime API

- Module: gui.shared.items_parameters.params
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:19Z
- Symbols: 285
- Resources: 0

## Runtime symbols

### gui.shared.items_parameters.params

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 116, 
  "attribute_names": [
    "ACTION_TYPES", 
    "AUTO_RELOAD_PROP_NAME", 
    "AUTO_SHOOT_CLIP_FIRE_RATE", 
    "BURST_FIRE_RATE", 
    "BigWorld", 
    "BonusTypes", 
    "CHASSIS_REPAIR_TIME", 
    "DUAL_ACCURACY_COOLING_DELAY", 
    "DUAL_GUN_CHARGE_TIME", 
    "EXTRAS_CAMOUFLAGE", 
    "EquipmentParams", 
    "HIDDEN_PARAM_DEFAULTS", 
    "ITEM_TYPES", 
    "Iterable", 
    "KPI", 
    "LOG_DEBUG", 
    "MAX_ART_NOTIFICATION_DELAY_PERK_VAL", 
    "MAX_DAMAGED_MODULES_DETECTION_PERK_VAL", 
    "MAX_STEERING_LOCK_ANGLE", 
    "MAX_VISION_RADIUS", 
    "METERS_PER_SECOND_TO_KILOMETERS_PER_HOUR", 
    "MIN_RELATIVE_VALUE", 
    "MIN_VISION_RADIUS", 
    "ONE_HUNDRED_PERCENTS", 
    "OptionalDeviceParams", 
    "PARAM_STATE", 
    "PIERCING_DISTANCES", 
    "ParameterBase", 
    "ParamsDictProxy", 
    "RELOAD_TIME_PROP_NAME", 
    "ROCKET_ACCELERATION_ENGINE_POWER", 
    "ROCKET_ACCELERATION_REUSE_AND_DURATION", 
    "ROCKET_ACCELERATION_SPEED_LIMITS", 
    "SHELL_LOADING_TIME_PROP_NAME", 
    "SHELL_TYPES", 
    "Sequence", 
    "SoftException", 
    "TEMPERATURE_AVG_DAMAGE_PER_MINUTE", 
    "TEMPERATURE_RELOAD_TIME", 
    "TURBOSHAFT_ENGINE_POWER", 
    "TURBOSHAFT_INVISIBILITY_MOVING_FACTOR", 
    "TURBOSHAFT_INVISIBILITY_STILL_FACTOR", 
    "TURBOSHAFT_SPEED_MODE_SPEED", 
    "TURBOSHAFT_SWITCH_OFF_TIME", 
    "TURBOSHAFT_SWITCH_ON_TIME", 
    "TURBOSHAFT_SWITCH_TIME", 
    "TWIN_GUN_SWITCH_FIRE_MODE_TIME", 
    "TWIN_GUN_TOP_SPEED", 
    "VehicleMechanicKeys", 
    "VehicleParams", 
    "WHEELED_SPEED_MODE_SPEED", 
    "WHEELED_SWITCH_OFF_TIME", 
    "WHEELED_SWITCH_ON_TIME", 
    "WHEELED_SWITCH_TIME", 
    "WeightedParam", 
    "_DO_TTC_LOG", 
    "_FACTOR_TO_SKILL_PENALTY_MAP", 
    "_Invisibility", 
    "_PenaltyInfo", 
    "_Weight", 
    "_processExtraBonuses", 
    "_timesToSecs", 
    "_universalSum", 
    "absolute_import", 
    "ceil", 
    "component_constants", 
    "computeDamageAtDist", 
    "computePiercingPowerAtDist", 
    "copy", 
    "crewMemberRealSkillLevel", 
    "decimal_round", 
    "division", 
    "findFirst", 
    "first", 
    "floor", 
    "functions", 
    "g_paramsCache", 
    "getClientCoolingDelay", 
    "getClientShotDispersion", 
    "getHeatedAimingTime", 
    "getMaxSteeringLockAngle", 
    "getMechanicsReloadDelay", 
    "getOptionalDeviceWeight", 
    "getRocketAccelerationEnginePower", 
    "getRocketAccelerationKpiFactors", 
    "getShotsPerMinute", 
    "getTemperatureRateOfFire", 
    "getTurboshaftEnginePower", 
    "getTypeInfoByIndex", 
    "hasVehicleDescrMechanic", 
    "isAutoReloadGun", 
    "isDualGun", 
    "isOverheatedUnlimitedGun", 
    "isSkillLearnt", 
    "isStunParamVisible", 
    "isTemperatureGun", 
    "isTwinGun", 
    "isUnlimitedClipGun", 
    "items_utils", 
    "iteritems", 
    "itervalues", 
    "lmap", 
    "lzip", 
    "map", 
    "math", 
    "namedtuple", 
    "old_div", 
    "operator", 
    "rateParameterState", 
    "round_py2_style", 
    "round_py2_style_int", 
    "tankmen", 
    "time_utils", 
    "typing", 
    "zip", 
    "zip_longest"
  ]
}

### gui.shared.items_parameters.params.ACTION_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BIT_PACK", 
    "FEATURE", 
    "MODIFICATION", 
    "PAIR_MODIFICATION"
  ], 
  "bases": []
}

### gui.shared.items_parameters.params.AUTO_RELOAD_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.AUTO_SHOOT_CLIP_FIRE_RATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.BURST_FIRE_RATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.BonusTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BASE_MODIFICATION", 
    "BATTLE_BOOSTER", 
    "EQUIPMENT", 
    "EXTRA", 
    "OPTIONAL_DEVICE", 
    "PAIR_MODIFICATION", 
    "PERK", 
    "POSSIBLE", 
    "ROLE", 
    "SKILL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.params.CHASSIS_REPAIR_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.DUAL_ACCURACY_COOLING_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.DUAL_GUN_CHARGE_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.EXTRAS_CAMOUFLAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.EquipmentParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "equipmentType", 
    "getParamsDict", 
    "nations"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.ParameterBase"
  ]
}

### gui.shared.items_parameters.params.EquipmentParams.equipmentType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.EquipmentParams"
}

### gui.shared.items_parameters.params.EquipmentParams.getParamsDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.EquipmentParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.EquipmentParams.nations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.EquipmentParams"
}

### gui.shared.items_parameters.params.ITEM_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### gui.shared.items_parameters.params.Iterable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.params.KPI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "Name", 
    "Type", 
    "_KPI__isDebuff", 
    "_KPI__isSituational", 
    "_KPI__name", 
    "_KPI__specValue", 
    "_KPI__type", 
    "_KPI__value", 
    "_KPI__vehicleTypes", 
    "getDescriptionR", 
    "getLongDescriptionR", 
    "isDebuff", 
    "isPositive", 
    "name", 
    "situational", 
    "specValue", 
    "type", 
    "value", 
    "vehicleTypes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.params.KPI.getDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.KPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.KPI.getLongDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.KPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.KPI.isDebuff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.KPI"
}

### gui.shared.items_parameters.params.KPI.isPositive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.KPI"
}

### gui.shared.items_parameters.params.KPI.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.KPI"
}

### gui.shared.items_parameters.params.KPI.situational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.KPI"
}

### gui.shared.items_parameters.params.KPI.specValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.KPI"
}

### gui.shared.items_parameters.params.KPI.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.KPI"
}

### gui.shared.items_parameters.params.KPI.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.KPI"
}

### gui.shared.items_parameters.params.KPI.vehicleTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.KPI"
}

### gui.shared.items_parameters.params.LOG_DEBUG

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

### gui.shared.items_parameters.params.MAX_ART_NOTIFICATION_DELAY_PERK_VAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.items_parameters.params.MAX_DAMAGED_MODULES_DETECTION_PERK_VAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.items_parameters.params.MAX_STEERING_LOCK_ANGLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.MAX_VISION_RADIUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.items_parameters.params.METERS_PER_SECOND_TO_KILOMETERS_PER_HOUR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.shared.items_parameters.params.MIN_RELATIVE_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.items_parameters.params.MIN_VISION_RADIUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.items_parameters.params.ONE_HUNDRED_PERCENTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.items_parameters.params.OptionalDeviceParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getCompatible", 
    "nations", 
    "weight"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.WeightedParam"
  ]
}

### gui.shared.items_parameters.params.OptionalDeviceParams._getCompatible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.OptionalDeviceParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.OptionalDeviceParams.nations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.OptionalDeviceParams"
}

### gui.shared.items_parameters.params.OptionalDeviceParams.weight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.OptionalDeviceParams"
}

### gui.shared.items_parameters.params.PARAM_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BETTER", 
    "NORMAL", 
    "NOT_APPLICABLE", 
    "SITUATIONAL", 
    "WORSE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.params.ParameterBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_extractRawParams", 
    "_getCompatible", 
    "_getPrecachedInfo", 
    "_getRawParams", 
    "getAllDataDict", 
    "getParamsDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.params.ParameterBase._extractRawParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.ParameterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/base_params.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.ParameterBase._getCompatible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.ParameterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/base_params.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.ParameterBase._getPrecachedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.ParameterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/base_params.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.ParameterBase._getRawParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.ParameterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/base_params.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.ParameterBase.getAllDataDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.ParameterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/base_params.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.ParameterBase.getParamsDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.ParameterBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/base_params.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.ParamsDictProxy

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

### gui.shared.items_parameters.params.ParamsDictProxy._ParamsDictProxy__checkConditions

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.ParamsDictProxy", 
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

### gui.shared.items_parameters.params.ParamsDictProxy._ParamsDictProxy__loadAllValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.ParamsDictProxy", 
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

### gui.shared.items_parameters.params.ParamsDictProxy.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.ParamsDictProxy", 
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

### gui.shared.items_parameters.params.ParamsDictProxy.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.ParamsDictProxy", 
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

### gui.shared.items_parameters.params.ParamsDictProxy.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.ParamsDictProxy", 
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

### gui.shared.items_parameters.params.ParamsDictProxy.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.ParamsDictProxy", 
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

### gui.shared.items_parameters.params.ParamsDictProxy.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.ParamsDictProxy", 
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

### gui.shared.items_parameters.params.ParamsDictProxy.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.ParamsDictProxy", 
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

### gui.shared.items_parameters.params.RELOAD_TIME_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.ROCKET_ACCELERATION_ENGINE_POWER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.ROCKET_ACCELERATION_REUSE_AND_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.ROCKET_ACCELERATION_SPEED_LIMITS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.SHELL_LOADING_TIME_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.SHELL_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ARMOR_PIERCING", 
    "ARMOR_PIERCING_CR", 
    "ARMOR_PIERCING_HE", 
    "HIGH_EXPLOSIVE", 
    "HIGH_EXPLOSIVE_LEGACY_NO_STUN", 
    "HIGH_EXPLOSIVE_LEGACY_STUN", 
    "HIGH_EXPLOSIVE_MODERN", 
    "HOLLOW_CHARGE", 
    "IMPROVED_POSTFIX", 
    "SMOKE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.params.Sequence

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "count", 
    "index"
  ], 
  "bases": [
    "_abcoll.Sized", 
    "_abcoll.Iterable", 
    "_abcoll.Container"
  ]
}

### gui.shared.items_parameters.params.Sequence.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.Sequence", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.Sequence.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.Sequence", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.SoftException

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

### gui.shared.items_parameters.params.TEMPERATURE_AVG_DAMAGE_PER_MINUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.TEMPERATURE_RELOAD_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.TURBOSHAFT_ENGINE_POWER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.TURBOSHAFT_INVISIBILITY_MOVING_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.TURBOSHAFT_INVISIBILITY_STILL_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.TURBOSHAFT_SPEED_MODE_SPEED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.TURBOSHAFT_SWITCH_OFF_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.TURBOSHAFT_SWITCH_ON_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.TURBOSHAFT_SWITCH_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.TWIN_GUN_SWITCH_FIRE_MODE_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.TWIN_GUN_TOP_SPEED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.VehicleMechanicKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.params.VehicleParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 135, 
  "attribute_names": [
    "_VehicleParams__adjustmentCoefficient", 
    "_VehicleParams__calcClipFireRate", 
    "_VehicleParams__calcClipFireRateSituational", 
    "_VehicleParams__calcParamWithSkillFactorAmp", 
    "_VehicleParams__calcRealChassisRepairTime", 
    "_VehicleParams__calcReloadTime", 
    "_VehicleParams__calculateCircularVisionRadius", 
    "_VehicleParams__calculateDamageOrPiercingRandom", 
    "_VehicleParams__currentShot", 
    "_VehicleParams__getChassisPhysics", 
    "_VehicleParams__getEnginePhysics", 
    "_VehicleParams__getEnginePower", 
    "_VehicleParams__getFactorValueFromSkill", 
    "_VehicleParams__getGunYawLimits", 
    "_VehicleParams__getInvisibilityValues", 
    "_VehicleParams__getKpiValueFromSkillConfig", 
    "_VehicleParams__getPitchLimitsValues", 
    "_VehicleParams__getRealSpeedLimit", 
    "_VehicleParams__getSwitchOffTime", 
    "_VehicleParams__getSwitchOnTime", 
    "_VehicleParams__getTerrainResistanceFactors", 
    "_VehicleParams__hasAutoReload", 
    "_VehicleParams__hasBurst", 
    "_VehicleParams__hasClipGun", 
    "_VehicleParams__hasDualGun", 
    "_VehicleParams__hasHydraulicSiegeMode", 
    "_VehicleParams__hasTurboshaftSwitchMode", 
    "_VehicleParams__hasTurret", 
    "_VehicleParams__hasTwinGun", 
    "_VehicleParams__hasUnlimitedClipGun", 
    "_VehicleParams__hasUnsupportedSwitchMode", 
    "_VehicleParams__hasVehicleMechanic", 
    "_VehicleParams__hasWheeledSwitchMode", 
    "_VehicleParams__mapGrounds", 
    "_VehicleParams__shotDispersionAngle", 
    "_VehicleParams__speedLimits", 
    "_getVehicleDescriptor", 
    "aimingTime", 
    "aimingTimeSituational", 
    "artNotificationDelayFactor", 
    "artNotificationDelayFactorSituational", 
    "autoReloadTime", 
    "autoReloadTimeSituational", 
    "autoShootClipFireRate", 
    "autoShootClipFireRateSituational", 
    "avgDamage", 
    "avgDamagePerMinute", 
    "avgDamagePerMinuteSituational", 
    "avgDamagePerSecond", 
    "avgPiercingPower", 
    "burstFireRate", 
    "chargeTime", 
    "chassisRepairTime", 
    "chassisRepairTimeSituational", 
    "chassisRotationSpeed", 
    "circularVisionRadius", 
    "circularVisionRadiusSituational", 
    "clipFireRate", 
    "clipFireRateSituational", 
    "continuousShotsPerMinute", 
    "damage", 
    "damagedModulesDetectionTime", 
    "damagedModulesDetectionTimeSituational", 
    "dualAccuracyAfterShotDispersionAngle", 
    "dualAccuracyCoolingDelay", 
    "enginePower", 
    "enginePowerPerTon", 
    "explosionRadius", 
    "fireExtinguishingRate", 
    "getAllDataDict", 
    "getBonuses", 
    "getParamsDict", 
    "getPenalties", 
    "gunYawLimits", 
    "hullArmor", 
    "invisibilityFactorAtShot", 
    "invisibilityMovingFactor", 
    "invisibilityStillFactor", 
    "maxHealth", 
    "maxMutableDamage", 
    "maxPiercingPower", 
    "maxSteeringLockAngle", 
    "mechanicsReloadDelay", 
    "minMutableDamage", 
    "minPiercingPower", 
    "piercingPower", 
    "pitchLimits", 
    "radioDistance", 
    "relativeArmor", 
    "relativeCamouflage", 
    "relativeMobility", 
    "relativePower", 
    "relativeVisibility", 
    "reloadTime", 
    "reloadTimeSecs", 
    "reloadTimeSecsSituational", 
    "reloadTimeSituational", 
    "rocketAccelerationEnginePower", 
    "rocketAccelerationReuseAndDuration", 
    "rocketAccelerationSpeedLimits", 
    "shellLoadingTime", 
    "shellLoadingTimeSituational", 
    "shotDispersionAngle", 
    "shotDispersionAngleSituational", 
    "softGroundFactor", 
    "speedLimits", 
    "stunMaxDuration", 
    "stunMinDuration", 
    "switchOffTime", 
    "switchOnTime", 
    "switchTime", 
    "temperatureAvgDamagePerMinute", 
    "temperatureReloadTime", 
    "turboshaftBurstFireRate", 
    "turboshaftEnginePower", 
    "turboshaftInvisibilityMovingFactor", 
    "turboshaftInvisibilityStillFactor", 
    "turboshaftSpeedModeSpeed", 
    "turboshaftSwitchOffTime", 
    "turboshaftSwitchOnTime", 
    "turboshaftSwitchTime", 
    "turretArmor", 
    "turretRotationSpeed", 
    "turretYawLimits", 
    "twinGunSwitchFireModeTime", 
    "twinGunTopSpeed", 
    "vehicleEnemySpottingTime", 
    "vehicleGunShotDispersionTurretRotation", 
    "vehicleWeight", 
    "wheelRiseSpeed", 
    "wheeledSpeedModeSpeed", 
    "wheeledSwitchOffTime", 
    "wheeledSwitchOnTime", 
    "wheeledSwitchTime", 
    "wheelsRotationSpeed"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.ParameterBase"
  ]
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__adjustmentCoefficient

- Kind: method
- Signature: (self, paramName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "paramName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__calcClipFireRate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isFromSituational"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__calcClipFireRateSituational

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__calcParamWithSkillFactorAmp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "baseVal", 
      "skillsFactors"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__calcRealChassisRepairTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chassisRepairTime", 
      "isSituational"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__calcReloadTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSituational"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__calculateCircularVisionRadius

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSituational"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__calculateDamageOrPiercingRandom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "avgParam", 
      "randomization", 
      "isNeedToRound"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__currentShot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__getChassisPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__getEnginePhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__getEnginePower

- Kind: method
- Signature: (self, power)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "power"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__getFactorValueFromSkill

- Kind: method
- Signature: (self, skillName, argName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skillName", 
      "argName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__getGunYawLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__getInvisibilityValues

- Kind: method
- Signature: (self, itemDescription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemDescription"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__getKpiValueFromSkillConfig

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "skillName", 
      "argName", 
      "kpiType"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "mul"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__getPitchLimitsValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__getRealSpeedLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__getSwitchOffTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__getSwitchOnTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__getTerrainResistanceFactors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasAutoReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasBurst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasClipGun

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasDualGun

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasHydraulicSiegeMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasTurboshaftSwitchMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasTurret

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasTwinGun

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasUnlimitedClipGun

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasUnsupportedSwitchMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasVehicleMechanic

- Kind: method
- Signature: (self, vehicleMechanic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleMechanic"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasWheeledSwitchMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__mapGrounds

- Kind: method
- Signature: (itemsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsDict"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__shotDispersionAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSituational"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__speedLimits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemDescr", 
      "miscAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams._getVehicleDescriptor

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams.aimingTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.aimingTimeSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.artNotificationDelayFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.artNotificationDelayFactorSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.autoReloadTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.autoReloadTimeSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.autoShootClipFireRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.autoShootClipFireRateSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.avgDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.avgDamagePerMinute

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.avgDamagePerMinuteSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.avgDamagePerSecond

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.avgPiercingPower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.burstFireRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.chargeTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.chassisRepairTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.chassisRepairTimeSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.chassisRotationSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.circularVisionRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.circularVisionRadiusSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.clipFireRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.clipFireRateSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.continuousShotsPerMinute

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.damage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.damagedModulesDetectionTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.damagedModulesDetectionTimeSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.dualAccuracyAfterShotDispersionAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.dualAccuracyCoolingDelay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.enginePower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.enginePowerPerTon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.explosionRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.fireExtinguishingRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.getAllDataDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams.getBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "ignoreDisabledPostProgression"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams.getParamsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "preload"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 990, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams.getPenalties

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 1078, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.VehicleParams.gunYawLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.hullArmor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.invisibilityFactorAtShot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.invisibilityMovingFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.invisibilityStillFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.maxMutableDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.maxPiercingPower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.maxSteeringLockAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.mechanicsReloadDelay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.minMutableDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.minPiercingPower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.piercingPower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.pitchLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.radioDistance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.relativeArmor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.relativeCamouflage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.relativeMobility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.relativePower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.relativeVisibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.reloadTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.reloadTimeSecs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.reloadTimeSecsSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.reloadTimeSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.rocketAccelerationEnginePower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.rocketAccelerationReuseAndDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.rocketAccelerationSpeedLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.shellLoadingTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.shellLoadingTimeSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.shotDispersionAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.shotDispersionAngleSituational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.softGroundFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.speedLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.stunMaxDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.stunMinDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.switchOffTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.switchOnTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.switchTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.temperatureAvgDamagePerMinute

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.temperatureReloadTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.turboshaftBurstFireRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.turboshaftEnginePower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.turboshaftInvisibilityMovingFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.turboshaftInvisibilityStillFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.turboshaftSpeedModeSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.turboshaftSwitchOffTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.turboshaftSwitchOnTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.turboshaftSwitchTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.turretArmor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.turretRotationSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.turretYawLimits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.twinGunSwitchFireModeTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.twinGunTopSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.vehicleEnemySpottingTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.vehicleGunShotDispersionTurretRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.vehicleWeight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.wheelRiseSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.wheeledSpeedModeSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.wheeledSwitchOffTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.wheeledSwitchOnTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.wheeledSwitchTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.VehicleParams.wheelsRotationSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

### gui.shared.items_parameters.params.WHEELED_SPEED_MODE_SPEED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.WHEELED_SWITCH_OFF_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.WHEELED_SWITCH_ON_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.WHEELED_SWITCH_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params.WeightedParam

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

### gui.shared.items_parameters.params.WeightedParam.weight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.WeightedParam"
}

### gui.shared.items_parameters.params._DO_TTC_LOG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.shared.items_parameters.params._Invisibility

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_Invisibility(current, atShot)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "atShot", 
    "current"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.items_parameters.params._Invisibility._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params._Invisibility", 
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

### gui.shared.items_parameters.params._Invisibility._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _Invisibility object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params._Invisibility", 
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

### gui.shared.items_parameters.params._Invisibility._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _Invisibility object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params._Invisibility", 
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

### gui.shared.items_parameters.params._Invisibility.atShot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params._Invisibility"
}

### gui.shared.items_parameters.params._Invisibility.current

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params._Invisibility"
}

### gui.shared.items_parameters.params._PenaltyInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_PenaltyInfo(roleName, value, vehicleIsNotNative)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "roleName", 
    "value", 
    "vehicleIsNotNative"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.items_parameters.params._PenaltyInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params._PenaltyInfo", 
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

### gui.shared.items_parameters.params._PenaltyInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _PenaltyInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params._PenaltyInfo", 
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

### gui.shared.items_parameters.params._PenaltyInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _PenaltyInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params._PenaltyInfo", 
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

### gui.shared.items_parameters.params._PenaltyInfo.roleName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params._PenaltyInfo"
}

### gui.shared.items_parameters.params._PenaltyInfo.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params._PenaltyInfo"
}

### gui.shared.items_parameters.params._PenaltyInfo.vehicleIsNotNative

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params._PenaltyInfo"
}

### gui.shared.items_parameters.params._Weight

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_Weight(current, max)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "current", 
    "max"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.items_parameters.params._Weight._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params._Weight", 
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

### gui.shared.items_parameters.params._Weight._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _Weight object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params._Weight", 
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

### gui.shared.items_parameters.params._Weight._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _Weight object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params._Weight", 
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

### gui.shared.items_parameters.params._Weight.current

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params._Weight"
}

### gui.shared.items_parameters.params._Weight.max

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params._Weight"
}

### gui.shared.items_parameters.params._processExtraBonuses

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params._timesToSecs

- Kind: function
- Signature: (timesPerMinutes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timesPerMinutes"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params._universalSum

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
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.ceil

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ceil(x)

Return the ceiling of x as a float.
This is the smallest integral value >= x.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "ceil(x)\n\nReturn the ceiling of x as a float.\nThis is the smallest integral value >= x.", 
    "kind": "native_callable"
  }
}

### gui.shared.items_parameters.params.computeDamageAtDist

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "damages", 
      "dist", 
      "modifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "<default:battle_modifiers_ext.battle_modifiers.BattleModifiers>"
    ], 
    "filename": "scripts/common/helpers_common.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.computePiercingPowerAtDist

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "piercingPower", 
      "dist", 
      "modifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "<default:battle_modifiers_ext.battle_modifiers.BattleModifiers>"
    ], 
    "filename": "scripts/common/helpers_common.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.crewMemberRealSkillLevel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "vehicle", 
      "skillName", 
      "commonWithIncrease", 
      "skipIrrelevantState", 
      "shouldIncrease"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.decimal_round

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

### gui.shared.items_parameters.params.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.floor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

floor(x)

Return the floor of x as a float.
This is the largest integral value <= x.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "floor(x)\n\nReturn the floor of x as a float.\nThis is the largest integral value <= x.", 
    "kind": "native_callable"
  }
}

### gui.shared.items_parameters.params.getClientCoolingDelay

- Kind: function
- Signature: (vehicleDescr, factors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescr", 
      "factors"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/functions.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.getClientShotDispersion

- Kind: function
- Signature: (vehicleDescr, shotDispersionFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescr", 
      "shotDispersionFactor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/functions.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.getHeatedAimingTime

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

### gui.shared.items_parameters.params.getMaxSteeringLockAngle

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

### gui.shared.items_parameters.params.getMechanicsReloadDelay

- Kind: function
- Signature: (mechanicsParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "mechanicsParams"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.getOptionalDeviceWeight

- Kind: function
- Signature: (itemDescr, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemDescr", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.getRocketAccelerationEnginePower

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

### gui.shared.items_parameters.params.getRocketAccelerationKpiFactors

- Kind: function
- Signature: (vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/functions.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.getShotsPerMinute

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

### gui.shared.items_parameters.params.getTemperatureRateOfFire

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

### gui.shared.items_parameters.params.getTurboshaftEnginePower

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

### gui.shared.items_parameters.params.getTypeInfoByIndex

- Kind: function
- Signature: (typeIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "typeIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.hasVehicleDescrMechanic

- Kind: function
- Signature: (vehicleDescriptor, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescriptor", 
      "mechanicKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_helpers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.isAutoReloadGun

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
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.isDualGun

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
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.isOverheatedUnlimitedGun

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

### gui.shared.items_parameters.params.isSkillLearnt

- Kind: function
- Signature: (skillName, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "skillName", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.isStunParamVisible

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

### gui.shared.items_parameters.params.isTemperatureGun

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

### gui.shared.items_parameters.params.isTwinGun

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

### gui.shared.items_parameters.params.isUnlimitedClipGun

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

### gui.shared.items_parameters.params.iteritems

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
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.items_parameters.params.itervalues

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
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.items_parameters.params.lmap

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

### gui.shared.items_parameters.params.lzip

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

### gui.shared.items_parameters.params.map

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

imap(func, *iterables) --> imap object

Make an iterator that computes the function using arguments from
each of the iterables.  Like map() except that it returns
an iterator instead of a list and that it stops when the shortest
iterable is exhausted instead of filling in None for shorter
iterables.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.params.namedtuple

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

### gui.shared.items_parameters.params.old_div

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

### gui.shared.items_parameters.params.rateParameterState

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "paramName", 
      "val1", 
      "val2", 
      "customQualityParams", 
      "isSituational"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params.round_py2_style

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

### gui.shared.items_parameters.params.round_py2_style_int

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

### gui.shared.items_parameters.params.zip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.params.zip_longest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip_longest(iter1 [,iter2 [...]], [fillvalue=None]) --> izip_longest object

Return an izip_longest object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the longest iterable in the argument sequence
is exhausted and then it raises StopIteration.  When the shorter iterables
are exhausted, the fillvalue is substituted in their place.  The fillvalue
defaults to None or can be specified by a keyword argument.


Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.items_parameters.params.BonusTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params.EquipmentParams — DECLARES_METHOD → gui.shared.items_parameters.params.EquipmentParams.getParamsDict (Runtime class dictionary)
- gui.shared.items_parameters.params.EquipmentParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.EquipmentParams.equipmentType (Runtime property descriptor)
- gui.shared.items_parameters.params.EquipmentParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.EquipmentParams.nations (Runtime property descriptor)
- gui.shared.items_parameters.params.EquipmentParams — INHERITS → gui.shared.items_parameters.base_params.ParameterBase (Runtime class __bases__)
- gui.shared.items_parameters.params.Iterable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params.KPI — DECLARES_METHOD → gui.shared.items_parameters.params.KPI.getDescriptionR (Runtime class dictionary)
- gui.shared.items_parameters.params.KPI — DECLARES_METHOD → gui.shared.items_parameters.params.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.shared.items_parameters.params.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.params.KPI.isDebuff (Runtime property descriptor)
- gui.shared.items_parameters.params.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.params.KPI.isPositive (Runtime property descriptor)
- gui.shared.items_parameters.params.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.params.KPI.name (Runtime property descriptor)
- gui.shared.items_parameters.params.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.params.KPI.situational (Runtime property descriptor)
- gui.shared.items_parameters.params.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.params.KPI.specValue (Runtime property descriptor)
- gui.shared.items_parameters.params.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.params.KPI.type (Runtime property descriptor)
- gui.shared.items_parameters.params.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.params.KPI.value (Runtime property descriptor)
- gui.shared.items_parameters.params.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.params.KPI.vehicleTypes (Runtime property descriptor)
- gui.shared.items_parameters.params.KPI — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params.OptionalDeviceParams — DECLARES_METHOD → gui.shared.items_parameters.params.OptionalDeviceParams._getCompatible (Runtime class dictionary)
- gui.shared.items_parameters.params.OptionalDeviceParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.OptionalDeviceParams.nations (Runtime property descriptor)
- gui.shared.items_parameters.params.OptionalDeviceParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.OptionalDeviceParams.weight (Runtime property descriptor)
- gui.shared.items_parameters.params.OptionalDeviceParams — INHERITS → gui.shared.items_parameters.base_params.WeightedParam (Runtime class __bases__)
- gui.shared.items_parameters.params.PARAM_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params.ParameterBase — DECLARES_METHOD → gui.shared.items_parameters.params.ParameterBase._extractRawParams (Runtime class dictionary)
- gui.shared.items_parameters.params.ParameterBase — DECLARES_METHOD → gui.shared.items_parameters.params.ParameterBase._getCompatible (Runtime class dictionary)
- gui.shared.items_parameters.params.ParameterBase — DECLARES_METHOD → gui.shared.items_parameters.params.ParameterBase._getPrecachedInfo (Runtime class dictionary)
- gui.shared.items_parameters.params.ParameterBase — DECLARES_METHOD → gui.shared.items_parameters.params.ParameterBase._getRawParams (Runtime class dictionary)
- gui.shared.items_parameters.params.ParameterBase — DECLARES_METHOD → gui.shared.items_parameters.params.ParameterBase.getAllDataDict (Runtime class dictionary)
- gui.shared.items_parameters.params.ParameterBase — DECLARES_METHOD → gui.shared.items_parameters.params.ParameterBase.getParamsDict (Runtime class dictionary)
- gui.shared.items_parameters.params.ParameterBase — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.params.ParamsDictProxy._ParamsDictProxy__checkConditions (Runtime class dictionary)
- gui.shared.items_parameters.params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.params.ParamsDictProxy._ParamsDictProxy__loadAllValues (Runtime class dictionary)
- gui.shared.items_parameters.params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.params.ParamsDictProxy.get (Runtime class dictionary)
- gui.shared.items_parameters.params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.params.ParamsDictProxy.items (Runtime class dictionary)
- gui.shared.items_parameters.params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.params.ParamsDictProxy.iteritems (Runtime class dictionary)
- gui.shared.items_parameters.params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.params.ParamsDictProxy.keys (Runtime class dictionary)
- gui.shared.items_parameters.params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.params.ParamsDictProxy.pop (Runtime class dictionary)
- gui.shared.items_parameters.params.ParamsDictProxy — DECLARES_METHOD → gui.shared.items_parameters.params.ParamsDictProxy.values (Runtime class dictionary)
- gui.shared.items_parameters.params.ParamsDictProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params.SHELL_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params.Sequence — DECLARES_METHOD → gui.shared.items_parameters.params.Sequence.count (Runtime class dictionary)
- gui.shared.items_parameters.params.Sequence — DECLARES_METHOD → gui.shared.items_parameters.params.Sequence.index (Runtime class dictionary)
- gui.shared.items_parameters.params.Sequence — INHERITS → _abcoll.Container (Runtime class __bases__)
- gui.shared.items_parameters.params.Sequence — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- gui.shared.items_parameters.params.Sequence — INHERITS → _abcoll.Sized (Runtime class __bases__)
- gui.shared.items_parameters.params.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.shared.items_parameters.params.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__adjustmentCoefficient (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__calcClipFireRate (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__calcClipFireRateSituational (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__calcParamWithSkillFactorAmp (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__calcRealChassisRepairTime (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__calcReloadTime (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__calculateCircularVisionRadius (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__calculateDamageOrPiercingRandom (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__currentShot (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__getChassisPhysics (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__getEnginePhysics (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__getEnginePower (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__getFactorValueFromSkill (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__getGunYawLimits (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__getInvisibilityValues (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__getKpiValueFromSkillConfig (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__getPitchLimitsValues (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__getRealSpeedLimit (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__getSwitchOffTime (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__getSwitchOnTime (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__getTerrainResistanceFactors (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasAutoReload (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasBurst (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasClipGun (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasDualGun (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasHydraulicSiegeMode (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasTurboshaftSwitchMode (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasTurret (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasTwinGun (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasUnlimitedClipGun (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasUnsupportedSwitchMode (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasVehicleMechanic (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasWheeledSwitchMode (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__mapGrounds (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__shotDispersionAngle (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._VehicleParams__speedLimits (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams._getVehicleDescriptor (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams.getAllDataDict (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams.getBonuses (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams.getParamsDict (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_METHOD → gui.shared.items_parameters.params.VehicleParams.getPenalties (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.aimingTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.aimingTimeSituational (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.artNotificationDelayFactor (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.artNotificationDelayFactorSituational (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.autoReloadTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.autoReloadTimeSituational (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.autoShootClipFireRate (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.autoShootClipFireRateSituational (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.avgDamage (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.avgDamagePerMinute (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.avgDamagePerMinuteSituational (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.avgDamagePerSecond (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.avgPiercingPower (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.burstFireRate (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.chargeTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.chassisRepairTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.chassisRepairTimeSituational (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.chassisRotationSpeed (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.circularVisionRadius (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.circularVisionRadiusSituational (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.clipFireRate (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.clipFireRateSituational (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.continuousShotsPerMinute (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.damage (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.damagedModulesDetectionTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.damagedModulesDetectionTimeSituational (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.dualAccuracyAfterShotDispersionAngle (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.dualAccuracyCoolingDelay (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.enginePower (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.enginePowerPerTon (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.explosionRadius (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.fireExtinguishingRate (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.gunYawLimits (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.hullArmor (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.invisibilityFactorAtShot (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.invisibilityMovingFactor (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.invisibilityStillFactor (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.maxHealth (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.maxMutableDamage (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.maxPiercingPower (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.maxSteeringLockAngle (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.mechanicsReloadDelay (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.minMutableDamage (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.minPiercingPower (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.piercingPower (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.pitchLimits (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.radioDistance (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.relativeArmor (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.relativeCamouflage (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.relativeMobility (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.relativePower (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.relativeVisibility (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.reloadTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.reloadTimeSecs (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.reloadTimeSecsSituational (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.reloadTimeSituational (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.rocketAccelerationEnginePower (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.rocketAccelerationReuseAndDuration (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.rocketAccelerationSpeedLimits (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.shellLoadingTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.shellLoadingTimeSituational (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.shotDispersionAngle (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.shotDispersionAngleSituational (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.softGroundFactor (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.speedLimits (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.stunMaxDuration (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.stunMinDuration (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.switchOffTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.switchOnTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.switchTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.temperatureAvgDamagePerMinute (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.temperatureReloadTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.turboshaftBurstFireRate (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.turboshaftEnginePower (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.turboshaftInvisibilityMovingFactor (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.turboshaftInvisibilityStillFactor (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.turboshaftSpeedModeSpeed (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.turboshaftSwitchOffTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.turboshaftSwitchOnTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.turboshaftSwitchTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.turretArmor (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.turretRotationSpeed (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.turretYawLimits (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.twinGunSwitchFireModeTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.twinGunTopSpeed (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.vehicleEnemySpottingTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.vehicleGunShotDispersionTurretRotation (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.vehicleWeight (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.wheelRiseSpeed (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.wheeledSpeedModeSpeed (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.wheeledSwitchOffTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.wheeledSwitchOnTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.wheeledSwitchTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — DECLARES_PROPERTY → gui.shared.items_parameters.params.VehicleParams.wheelsRotationSpeed (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams — INHERITS → gui.shared.items_parameters.base_params.ParameterBase (Runtime class __bases__)
- gui.shared.items_parameters.params.WeightedParam — DECLARES_PROPERTY → gui.shared.items_parameters.params.WeightedParam.weight (Runtime property descriptor)
- gui.shared.items_parameters.params.WeightedParam — INHERITS → gui.shared.items_parameters.base_params.CompatibleParams (Runtime class __bases__)
- gui.shared.items_parameters.params._Invisibility — DECLARES_METHOD → gui.shared.items_parameters.params._Invisibility._asdict (Runtime class dictionary)
- gui.shared.items_parameters.params._Invisibility — DECLARES_METHOD → gui.shared.items_parameters.params._Invisibility._make (Runtime class dictionary)
- gui.shared.items_parameters.params._Invisibility — DECLARES_METHOD → gui.shared.items_parameters.params._Invisibility._replace (Runtime class dictionary)
- gui.shared.items_parameters.params._Invisibility — DECLARES_PROPERTY → gui.shared.items_parameters.params._Invisibility.atShot (Runtime property descriptor)
- gui.shared.items_parameters.params._Invisibility — DECLARES_PROPERTY → gui.shared.items_parameters.params._Invisibility.current (Runtime property descriptor)
- gui.shared.items_parameters.params._Invisibility — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.items_parameters.params._PenaltyInfo — DECLARES_METHOD → gui.shared.items_parameters.params._PenaltyInfo._asdict (Runtime class dictionary)
- gui.shared.items_parameters.params._PenaltyInfo — DECLARES_METHOD → gui.shared.items_parameters.params._PenaltyInfo._make (Runtime class dictionary)
- gui.shared.items_parameters.params._PenaltyInfo — DECLARES_METHOD → gui.shared.items_parameters.params._PenaltyInfo._replace (Runtime class dictionary)
- gui.shared.items_parameters.params._PenaltyInfo — DECLARES_PROPERTY → gui.shared.items_parameters.params._PenaltyInfo.roleName (Runtime property descriptor)
- gui.shared.items_parameters.params._PenaltyInfo — DECLARES_PROPERTY → gui.shared.items_parameters.params._PenaltyInfo.value (Runtime property descriptor)
- gui.shared.items_parameters.params._PenaltyInfo — DECLARES_PROPERTY → gui.shared.items_parameters.params._PenaltyInfo.vehicleIsNotNative (Runtime property descriptor)
- gui.shared.items_parameters.params._PenaltyInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.items_parameters.params._Weight — DECLARES_METHOD → gui.shared.items_parameters.params._Weight._asdict (Runtime class dictionary)
- gui.shared.items_parameters.params._Weight — DECLARES_METHOD → gui.shared.items_parameters.params._Weight._make (Runtime class dictionary)
- gui.shared.items_parameters.params._Weight — DECLARES_METHOD → gui.shared.items_parameters.params._Weight._replace (Runtime class dictionary)
- gui.shared.items_parameters.params._Weight — DECLARES_PROPERTY → gui.shared.items_parameters.params._Weight.current (Runtime property descriptor)
- gui.shared.items_parameters.params._Weight — DECLARES_PROPERTY → gui.shared.items_parameters.params._Weight.max (Runtime property descriptor)
- gui.shared.items_parameters.params._Weight — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.items_parameters.params.map — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params.zip_longest — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params.zip — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- gui.shared.items_parameters.params — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.items_parameters.params — IMPORTS → copy (Runtime module namespace reference)
- gui.shared.items_parameters.params — IMPORTS → gui.shared.items_parameters.functions (Runtime module namespace reference)
- gui.shared.items_parameters.params — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.shared.items_parameters.params — IMPORTS → items.components.component_constants (Runtime module namespace reference)
- gui.shared.items_parameters.params — IMPORTS → items.tankmen (Runtime module namespace reference)
- gui.shared.items_parameters.params — IMPORTS → items.utils (Runtime module namespace reference)
- gui.shared.items_parameters.params — IMPORTS → math (Runtime module namespace reference)
- gui.shared.items_parameters.params — IMPORTS → operator (Runtime module namespace reference)
- gui.shared.items_parameters.params — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:19Z | runtime_introspection | Read-only REPL inventory: 285 symbols and 217 relationships.
