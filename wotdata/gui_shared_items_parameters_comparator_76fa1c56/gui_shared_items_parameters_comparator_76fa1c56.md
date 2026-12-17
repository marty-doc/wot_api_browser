# gui.shared.items_parameters.comparator runtime API

- Module: gui.shared.items_parameters.comparator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:13Z
- Symbols: 61
- Resources: 0

## Runtime symbols

### gui.shared.items_parameters.comparator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "AUTO_SHOOT_CLIP_FIRE_RATE", 
    "BACKWARD_QUALITY_PARAMS", 
    "BURST_FIRE_RATE", 
    "BURST_TIME_INTERVAL", 
    "BonusTypes", 
    "CHASSIS_REPAIR_TIME", 
    "CONDITIONAL_BONUSES", 
    "CREW_LEVEL_INCREASE_AFFECTING_PARAMS", 
    "DEFAULT_AVG_VALUE", 
    "DISPERSION_RADIUS", 
    "DUAL_ACCURACY_COOLING_DELAY", 
    "DUAL_GUN_CHARGE_TIME", 
    "DUAL_GUN_RATE_TIME", 
    "ItemsComparator", 
    "KPI", 
    "NEGATIVE_PARAMS", 
    "NOT_HARD_DEPENDENCY", 
    "PARAMS_NORMALIZATION_MAP", 
    "PARAMS_WITH_IGNORED_EMPTY_VALUES", 
    "PARAM_STATE", 
    "PENETRATION_LOSS", 
    "ROUND_PARAMS", 
    "SHELL_LOADING_TIME_PROP_NAME", 
    "SHOT_DISPERSION_ANGLE", 
    "TURBOSHAFT_INVISIBILITY_MOVING_FACTOR", 
    "TURBOSHAFT_INVISIBILITY_STILL_FACTOR", 
    "TURBOSHAFT_SWITCH_TIME", 
    "TWIN_GUN_RELOAD_ONE_GUN_TIME", 
    "TWIN_GUN_RELOAD_TWO_GUN_TIME", 
    "VehiclesComparator", 
    "WHEELED_SWITCH_OFF_TIME", 
    "WHEELED_SWITCH_ON_TIME", 
    "_CUSTOM_QUALITY_PARAMS", 
    "_ParameterInfo", 
    "_getComparableValue", 
    "_getParamStateInfo", 
    "_logger", 
    "absolute_import", 
    "addParameterValuesOfTheSameType", 
    "collections", 
    "combineParameterInfos", 
    "decimal_round", 
    "first", 
    "getParamExtendedData", 
    "iteritems", 
    "logging", 
    "normalizeClipFireRateValue", 
    "normalizeShotDispersionValue", 
    "params_cache", 
    "rateParameterState", 
    "round_py2_style", 
    "sys", 
    "typing"
  ]
}

### gui.shared.items_parameters.comparator.AUTO_SHOOT_CLIP_FIRE_RATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.comparator.BURST_FIRE_RATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.comparator.BURST_TIME_INTERVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.comparator.BonusTypes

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

### gui.shared.items_parameters.comparator.CHASSIS_REPAIR_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.comparator.DISPERSION_RADIUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.comparator.DUAL_ACCURACY_COOLING_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.comparator.DUAL_GUN_CHARGE_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.comparator.DUAL_GUN_RATE_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.comparator.ItemsComparator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getPenaltiesAndBonuses", 
    "getAllDifferentParams", 
    "getExtendedData", 
    "getPenalties"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.comparator.ItemsComparator._getPenaltiesAndBonuses

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.comparator.ItemsComparator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.comparator.ItemsComparator.getAllDifferentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.comparator.ItemsComparator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.comparator.ItemsComparator.getExtendedData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.comparator.ItemsComparator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "paramName", 
      "hasNormalization"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.comparator.ItemsComparator.getPenalties

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.comparator.ItemsComparator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.comparator.KPI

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

### gui.shared.items_parameters.comparator.KPI.getDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.comparator.KPI", 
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

### gui.shared.items_parameters.comparator.KPI.getLongDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.comparator.KPI", 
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

### gui.shared.items_parameters.comparator.KPI.isDebuff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.comparator.KPI"
}

### gui.shared.items_parameters.comparator.KPI.isPositive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.comparator.KPI"
}

### gui.shared.items_parameters.comparator.KPI.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.comparator.KPI"
}

### gui.shared.items_parameters.comparator.KPI.situational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.comparator.KPI"
}

### gui.shared.items_parameters.comparator.KPI.specValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.comparator.KPI"
}

### gui.shared.items_parameters.comparator.KPI.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.comparator.KPI"
}

### gui.shared.items_parameters.comparator.KPI.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.comparator.KPI"
}

### gui.shared.items_parameters.comparator.KPI.vehicleTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.comparator.KPI"
}

### gui.shared.items_parameters.comparator.PARAM_STATE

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

### gui.shared.items_parameters.comparator.PENETRATION_LOSS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.comparator.SHELL_LOADING_TIME_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.comparator.SHOT_DISPERSION_ANGLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.comparator.TURBOSHAFT_INVISIBILITY_MOVING_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.comparator.TURBOSHAFT_INVISIBILITY_STILL_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.comparator.TURBOSHAFT_SWITCH_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.comparator.TWIN_GUN_RELOAD_ONE_GUN_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.comparator.TWIN_GUN_RELOAD_TWO_GUN_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.comparator.VehiclesComparator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_VehiclesComparator__getConditionalBonuses", 
    "_VehiclesComparator__getCurrentParamBonuses", 
    "_VehiclesComparator__getPossibleParamBonuses", 
    "_VehiclesComparator__getUnmatchedDependency", 
    "_getPenaltiesAndBonuses", 
    "getExtendedData", 
    "getPenalties", 
    "hasBonusOfType"
  ], 
  "bases": [
    "gui.shared.items_parameters.comparator.ItemsComparator"
  ]
}

### gui.shared.items_parameters.comparator.VehiclesComparator._VehiclesComparator__getConditionalBonuses

- Kind: method
- Signature: (self, paramName, possibleBonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.comparator.VehiclesComparator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "paramName", 
      "possibleBonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.comparator.VehiclesComparator._VehiclesComparator__getCurrentParamBonuses

- Kind: method
- Signature: (self, paramName, possibleBonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.comparator.VehiclesComparator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "paramName", 
      "possibleBonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.comparator.VehiclesComparator._VehiclesComparator__getPossibleParamBonuses

- Kind: method
- Signature: (self, paramName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.comparator.VehiclesComparator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "paramName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.comparator.VehiclesComparator._VehiclesComparator__getUnmatchedDependency

- Kind: method
- Signature: (self, paramName, activeBonuses, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.comparator.VehiclesComparator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "paramName", 
      "activeBonuses", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.comparator.VehiclesComparator._getPenaltiesAndBonuses

- Kind: method
- Signature: (self, paramName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.comparator.VehiclesComparator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "paramName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.comparator.VehiclesComparator.getExtendedData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.comparator.VehiclesComparator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "paramName", 
      "hasNormalization"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.comparator.VehiclesComparator.getPenalties

- Kind: method
- Signature: (self, paramName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.comparator.VehiclesComparator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "paramName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.comparator.VehiclesComparator.hasBonusOfType

- Kind: method
- Signature: (self, bnsType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.comparator.VehiclesComparator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bnsType"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.comparator.WHEELED_SWITCH_OFF_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.comparator.WHEELED_SWITCH_ON_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.comparator._ParameterInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getParamDiff"
  ], 
  "bases": [
    "gui.shared.items_parameters.comparator._ParameterInfo"
  ]
}

### gui.shared.items_parameters.comparator._ParameterInfo.getParamDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.comparator._ParameterInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.comparator._getComparableValue

- Kind: function
- Signature: (currentValue, comparableList, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "currentValue", 
      "comparableList", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.comparator._getParamStateInfo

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
      "customReverted", 
      "isSituational"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.comparator._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.shared.items_parameters.comparator.addParameterValuesOfTheSameType

- Kind: function
- Signature: (val1, val2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "val1", 
      "val2"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.comparator.combineParameterInfos

- Kind: function
- Signature: (paramInfos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "paramInfos"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.comparator.decimal_round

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

### gui.shared.items_parameters.comparator.first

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

### gui.shared.items_parameters.comparator.getParamExtendedData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "paramName", 
      "value", 
      "otherValue", 
      "penalties", 
      "customQualityParams", 
      "isSituational", 
      "hasNormalization", 
      "highlightedBonuses"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      "", 
      "False", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.comparator.iteritems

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

### gui.shared.items_parameters.comparator.normalizeClipFireRateValue

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.comparator.normalizeShotDispersionValue

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.comparator.rateParameterState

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

### gui.shared.items_parameters.comparator.round_py2_style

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.items_parameters.comparator.BonusTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.comparator.ItemsComparator — DECLARES_METHOD → gui.shared.items_parameters.comparator.ItemsComparator._getPenaltiesAndBonuses (Runtime class dictionary)
- gui.shared.items_parameters.comparator.ItemsComparator — DECLARES_METHOD → gui.shared.items_parameters.comparator.ItemsComparator.getAllDifferentParams (Runtime class dictionary)
- gui.shared.items_parameters.comparator.ItemsComparator — DECLARES_METHOD → gui.shared.items_parameters.comparator.ItemsComparator.getExtendedData (Runtime class dictionary)
- gui.shared.items_parameters.comparator.ItemsComparator — DECLARES_METHOD → gui.shared.items_parameters.comparator.ItemsComparator.getPenalties (Runtime class dictionary)
- gui.shared.items_parameters.comparator.ItemsComparator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.comparator.KPI — DECLARES_METHOD → gui.shared.items_parameters.comparator.KPI.getDescriptionR (Runtime class dictionary)
- gui.shared.items_parameters.comparator.KPI — DECLARES_METHOD → gui.shared.items_parameters.comparator.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.shared.items_parameters.comparator.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.comparator.KPI.isDebuff (Runtime property descriptor)
- gui.shared.items_parameters.comparator.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.comparator.KPI.isPositive (Runtime property descriptor)
- gui.shared.items_parameters.comparator.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.comparator.KPI.name (Runtime property descriptor)
- gui.shared.items_parameters.comparator.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.comparator.KPI.situational (Runtime property descriptor)
- gui.shared.items_parameters.comparator.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.comparator.KPI.specValue (Runtime property descriptor)
- gui.shared.items_parameters.comparator.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.comparator.KPI.type (Runtime property descriptor)
- gui.shared.items_parameters.comparator.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.comparator.KPI.value (Runtime property descriptor)
- gui.shared.items_parameters.comparator.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.comparator.KPI.vehicleTypes (Runtime property descriptor)
- gui.shared.items_parameters.comparator.KPI — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.comparator.PARAM_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.comparator.VehiclesComparator — DECLARES_METHOD → gui.shared.items_parameters.comparator.VehiclesComparator._VehiclesComparator__getConditionalBonuses (Runtime class dictionary)
- gui.shared.items_parameters.comparator.VehiclesComparator — DECLARES_METHOD → gui.shared.items_parameters.comparator.VehiclesComparator._VehiclesComparator__getCurrentParamBonuses (Runtime class dictionary)
- gui.shared.items_parameters.comparator.VehiclesComparator — DECLARES_METHOD → gui.shared.items_parameters.comparator.VehiclesComparator._VehiclesComparator__getPossibleParamBonuses (Runtime class dictionary)
- gui.shared.items_parameters.comparator.VehiclesComparator — DECLARES_METHOD → gui.shared.items_parameters.comparator.VehiclesComparator._VehiclesComparator__getUnmatchedDependency (Runtime class dictionary)
- gui.shared.items_parameters.comparator.VehiclesComparator — DECLARES_METHOD → gui.shared.items_parameters.comparator.VehiclesComparator._getPenaltiesAndBonuses (Runtime class dictionary)
- gui.shared.items_parameters.comparator.VehiclesComparator — DECLARES_METHOD → gui.shared.items_parameters.comparator.VehiclesComparator.getExtendedData (Runtime class dictionary)
- gui.shared.items_parameters.comparator.VehiclesComparator — DECLARES_METHOD → gui.shared.items_parameters.comparator.VehiclesComparator.getPenalties (Runtime class dictionary)
- gui.shared.items_parameters.comparator.VehiclesComparator — DECLARES_METHOD → gui.shared.items_parameters.comparator.VehiclesComparator.hasBonusOfType (Runtime class dictionary)
- gui.shared.items_parameters.comparator.VehiclesComparator — INHERITS → gui.shared.items_parameters.comparator.ItemsComparator (Runtime class __bases__)
- gui.shared.items_parameters.comparator._ParameterInfo — DECLARES_METHOD → gui.shared.items_parameters.comparator._ParameterInfo.getParamDiff (Runtime class dictionary)
- gui.shared.items_parameters.comparator._ParameterInfo — INHERITS → gui.shared.items_parameters.comparator._ParameterInfo (Runtime class __bases__)
- gui.shared.items_parameters.comparator — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.items_parameters.comparator — IMPORTS → collections (Runtime module namespace reference)
- gui.shared.items_parameters.comparator — IMPORTS → gui.shared.items_parameters.params_cache (Runtime module namespace reference)
- gui.shared.items_parameters.comparator — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.items_parameters.comparator — IMPORTS → sys (Runtime module namespace reference)
- gui.shared.items_parameters.comparator — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:13Z | runtime_introspection | Read-only REPL inventory: 61 symbols and 35 relationships.
